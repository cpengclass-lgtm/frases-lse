# Entrenamiento de la IA pequeña de LSE en un ordenador sin tarjeta gráfica (así se hizo el modelo de data/ia/).
# Pasos (Python 3.12; torch, transformers 5, trl, datasets, orbax-checkpoint, jax para el paso 2; litert-torch-nightly para el 4):
#  1. Descargar Gemma 3 270M (instrucciones) de Google: gs://gemma-data/checkpoints/gemma3-270m-it/
#     y el tokenizador gs://gemma-data/tokenizers/tokenizer_gemma3.model (los términos de uso de Gemma se aplican).
#  2. Pasarlo al formato de Hugging Face con convert_gemma3_weights.py de transformers:
#     --variant=gemma3_270m --include_chat_template=True --include_vision_encoder=False --output_path=BASE
#  3. python entrenar_cpu.py BASE SALIDA [ÉPOCAS]   (entrena, guarda el modelo y lo pone a prueba con test.jsonl)
#  4. litert-torch export_hf SALIDA --output_dir=LIT --target=cpu_gpu --externalize_embedder=True
#        --quantization_recipe=dynamic_wi8_afp32 --prefill_lengths=128 --cache_length=512
#  5. split -b 95000000 -d -a 3 LIT/model.litertlm data/ia/model.litertlm.  y actualizar data/ia/modelo.json
# La app carga el modelo con activaciones de 32 bits: con las de 16 bits, Gemma solo devuelve <pad>.
import json, sys, time, torch, unicodedata
from datasets import load_dataset
from transformers import AutoTokenizer, AutoModelForCausalLM
from trl import SFTTrainer, SFTConfig
torch.set_num_threads(4)
BASE, OUT = sys.argv[1], sys.argv[2]
import os; D = os.path.dirname(os.path.abspath(__file__)) + '/'
data = load_dataset('json', data_files={'train': D + 'train.jsonl', 'test': D + 'test.jsonl'})
to_pc = lambda ex: {'prompt': ex['messages'][:1], 'completion': ex['messages'][1:]}
train = data['train'].map(to_pc, remove_columns=['messages'])
tok = AutoTokenizer.from_pretrained(BASE)
model = AutoModelForCausalLM.from_pretrained(BASE, dtype=torch.float32, attn_implementation='eager')
cfg = SFTConfig(output_dir=OUT + '-run', num_train_epochs=int(sys.argv[3]) if len(sys.argv)>3 else 6, learning_rate=5e-5, per_device_train_batch_size=16,
    lr_scheduler_type='cosine', warmup_steps=7, logging_steps=10, save_strategy='no', report_to='none',
    max_length=128, use_cpu=True, bf16=False, fp16=False, dataloader_num_workers=0)
t = time.time()
SFTTrainer(model=model, args=cfg, train_dataset=train, processing_class=tok).train()
print('train secs', round(time.time() - t))
model.eval(); model.save_pretrained(OUT); tok.save_pretrained(OUT)
def glosa(f):
    s = tok.apply_chat_template([{'role': 'user', 'content': f}], add_generation_prompt=True, tokenize=False)
    ids = tok(s, return_tensors='pt', add_special_tokens=False).input_ids
    with torch.no_grad(): out = model.generate(ids, max_new_tokens=40, do_sample=False)
    return tok.decode(out[0][ids.shape[1]:], skip_special_tokens=True).replace('<end_of_turn>','').strip().split('\n')[0]
norm = lambda s: unicodedata.normalize('NFC', s.upper()).replace(',', ' ').split()
ex, f1s, rows = 0, [], []
for r in data['test']:
    f, g = r['messages'][0]['content'], r['messages'][1]['content']; p = glosa(f); a, b = norm(p), norm(g)
    c = sum(min(a.count(w), b.count(w)) for w in set(a)); f1s.append(0 if not c else 2 * c / (len(a) + len(b))); ex += a == b
    rows.append({'es': f, 'gold': g, 'pred': p})
json.dump(rows, open(OUT+'/test_preds.json', 'w'), ensure_ascii=False, indent=1)
print(f'exact {ex}/{len(rows)} f1 {sum(f1s)/len(f1s):.2f}')
for f in ['Me pica el ojo', 'Esta comida pica mucho', 'A ella no le gusta cuando la llamo por la noche', 'Mi novia es española', 'Mañana voy al médico con mi madre']:
    print(f, '->', glosa(f))
