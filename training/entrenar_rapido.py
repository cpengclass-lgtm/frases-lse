"""Igual que entrenar_cpu.py (mismos pasos, tasa y pérdida solo en la respuesta), pero unas 4 veces más rápido en CPU:
calcula las probabilidades solo en los signos de la respuesta, junta frases de largo parecido y usa bf16 si el procesador lo tiene.
Uso: python entrenar_rapido.py BASE SALIDA [ÉPOCAS]. Después: evaluar con evalv.py y exportar como dice entrenar_cpu.py."""
import json, math, os, random, sys, time, torch
from transformers import AutoTokenizer, AutoModelForCausalLM
torch.set_num_threads(os.cpu_count()); random.seed(0); torch.manual_seed(0)
BASE, OUT = sys.argv[1], sys.argv[2]; EP = int(sys.argv[3]) if len(sys.argv) > 3 else 3
BS, LR, WARM = 16, 5e-5, 7
D = os.path.dirname(os.path.abspath(__file__)) + '/'
tok = AutoTokenizer.from_pretrained(BASE)
model = AutoModelForCausalLM.from_pretrained(BASE, dtype=torch.float32, attn_implementation='sdpa'); model.train()
def enc(l):
    r = json.loads(l)['messages']
    a = tok(tok.apply_chat_template(r[:1], add_generation_prompt=True, tokenize=False), add_special_tokens=False).input_ids
    b = tok(tok.apply_chat_template(r, tokenize=False), add_special_tokens=False).input_ids
    assert b[:len(a)] == a
    return b[:128], len(a)
data = [enc(l) for l in open(D + 'train.jsonl', encoding='utf-8') if l.strip()]
def batches():
    random.shuffle(data); out = []
    for i in range(0, len(data), BS * 16):
        c = sorted(data[i:i + BS * 16], key=lambda x: len(x[0])); out += [c[j:j + BS] for j in range(0, len(c), BS)]
    random.shuffle(out); return out
total = EP * math.ceil(len(data) / BS)
opt = torch.optim.AdamW(model.parameters(), lr=LR, weight_decay=0.0, fused=True)
sch = torch.optim.lr_scheduler.LambdaLR(opt, lambda s: (s + 1) / WARM if s < WARM else 0.5 * (1 + math.cos(math.pi * (s - WARM) / max(1, total - WARM))))
step, t, acc = 0, time.time(), 0
for ep in range(EP):
    for b in batches():
        L = max(len(x) for x, _ in b); ids = torch.zeros(len(b), L, dtype=torch.long); att = ids.clone(); lab = ids - 100
        for i, (x, n) in enumerate(b): ids[i, :len(x)] = torch.tensor(x); att[i, :len(x)] = 1; lab[i, n:len(x)] = torch.tensor(x[n:])
        with torch.autocast('cpu', torch.bfloat16):
            h = model.model(input_ids=ids, attention_mask=att).last_hidden_state[:, :-1]; y = lab[:, 1:]; k = y != -100
            lo = model.lm_head(h[k])
        loss = torch.nn.functional.cross_entropy(lo.float(), y[k]); loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0); opt.step(); sch.step(); opt.zero_grad(); step += 1; acc += loss.item()
        if step % 20 == 0: print(f'{step}/{total} pérdida {acc / 20:.3f} {time.time() - t:.0f}s', flush=True); acc = 0
    model.save_pretrained(OUT); tok.save_pretrained(OUT); print('época', ep + 1, 'guardada', flush=True)
