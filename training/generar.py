# Genera frases de práctica (español -> glosa LSE) con plantillas y el vocabulario de las tarjetas.
# Las glosas siguen las reglas de la app: TIEMPO SUJETO LUGAR OBJETO VERBO NEGACIÓN/MODAL PREGUNTA,
# y las elecciones de Cal (acabar de = YA, ir a = sin IR, hay que = NECESITAR, tener ganas = APETECER…).
# Después, check.js comprueba cada par (signos del DILSE, gramática) y solo se guardan los que pasan.
# Uso: python3 generar.py [N] > pares_gen.tsv
import random, sys

random.seed(20261225)
N = int(sys.argv[1]) if len(sys.argv) > 1 else 3500

# --- vocabulario (palabra, género) ---
OBJ = {'bolígrafo': 'm', 'papel': 'm', 'bolso': 'm', 'reloj': 'm', 'paraguas': 'm', 'regalo': 'm', 'juguete': 'm',
       'cuchara': 'f', 'vaso': 'm', 'plato': 'm', 'llave': 'f', 'mesa': 'f', 'silla': 'f', 'cama': 'f', 'nevera': 'f',
       'televisión': 'f', 'camisa': 'f', 'pantalón': 'm', 'abrigo': 'm', 'vestido': 'm', 'gorro': 'm', 'libro': 'm',
       'ordenador': 'm', 'teléfono': 'm', 'móvil': 'm', 'mapa': 'm', 'coche': 'm', 'billete': 'm', 'pasaporte': 'm',
       'cámara': 'f', 'audífono': 'm', 'contrato': 'm', 'mensaje': 'm', 'formulario': 'm'}
FOOD = {'manzana': 'f', 'plátano': 'm', 'queso': 'm', 'sopa': 'f', 'helado': 'm', 'galleta': 'f', 'pizza': 'f',
        'pan': 'm', 'carne': 'f', 'pescado': 'm', 'fruta': 'f', 'verdura': 'f', 'huevo': 'm', 'arroz': 'm'}
DRINK = {'té': 'm', 'zumo': 'm', 'cerveza': 'f', 'vino': 'm', 'leche': 'f', 'café': 'm', 'agua': 'f'}
PLACE = {'casa': 'f', 'cocina': 'f', 'tienda': 'f', 'banco': 'm', 'farmacia': 'f', 'estación': 'f', 'oficina': 'f',
         'colegio': 'm', 'hospital': 'm', 'restaurante': 'm', 'cine': 'm', 'playa': 'f', 'hotel': 'm',
         'universidad': 'f', 'ayuntamiento': 'm', 'montaña': 'f', 'fiesta': 'f', 'trabajo': 'm', 'reunión': 'f',
         'asociación': 'f', 'clase': 'f'}
PEOPLE = {'madre': 'f', 'padre': 'm', 'hermano': 'm', 'hermana': 'f', 'abuelo': 'm', 'abuela': 'f', 'hijo': 'm',
          'hija': 'f', 'tío': 'm', 'tía': 'f', 'primo': 'm', 'amigo': 'm', 'vecino': 'm', 'jefe': 'm',
          'compañero': 'm', 'profesor': 'm', 'novio': 'm', 'novia': 'f'}
ANIMAL = {'pájaro': 'm', 'pez': 'm', 'caballo': 'm', 'vaca': 'f', 'cerdo': 'm', 'conejo': 'm', 'ratón': 'm',
          'oveja': 'f', 'perro': 'm', 'gato': 'm'}
COLOR = ['rojo', 'azul', 'verde', 'amarillo', 'negro', 'blanco', 'gris', 'marrón', 'naranja', 'rosa']
ADJ_THING = ['grande', 'pequeño', 'nuevo', 'viejo', 'caro', 'barato', 'bonito', 'cómodo', 'importante', 'diferente']
ADJ_STATE = ['contento', 'triste', 'enfadado', 'cansado', 'enfermo', 'preocupado', 'nervioso', 'orgulloso',
             'aburrido', 'sorprendido', 'ocupado', 'decepcionado', 'aliviado']
ADJ_CHAR = ['tímido', 'generoso', 'egoísta', 'humilde', 'sensible', 'sordo',
            'oyente', 'simpático', 'alto']
COUNTRY = ['España', 'Francia', 'Inglaterra', 'Italia', 'Portugal']
DAYS = ['lunes', 'martes', 'miércoles', 'jueves', 'viernes', 'sábado', 'domingo']

# --- verbos ---
# infinitivo: (presente yo, tú, él, nosotros, ellos), pretérito yo, pretérito él, gerundio
IRR = {
    'ir': ('voy vas va vamos van', 'fui', 'fue', 'yendo'), 'venir': ('vengo vienes viene venimos vienen', 'vine', 'vino', 'viniendo'),
    'tener': ('tengo tienes tiene tenemos tienen', 'tuve', 'tuvo', 'teniendo'), 'hacer': ('hago haces hace hacemos hacen', 'hice', 'hizo', 'haciendo'),
    'querer': ('quiero quieres quiere queremos quieren', 'quise', 'quiso', 'queriendo'), 'poder': ('puedo puedes puede podemos pueden', 'pude', 'pudo', 'pudiendo'),
    'dormir': ('duermo duermes duerme dormimos duermen', 'dormí', 'durmió', 'durmiendo'), 'jugar': ('juego juegas juega jugamos juegan', 'jugué', 'jugó', 'jugando'),
    'entender': ('entiendo entiendes entiende entendemos entienden', 'entendí', 'entendió', 'entendiendo'),
    'saber': ('sé sabes sabe sabemos saben', 'supe', 'supo', 'sabiendo'), 'ver': ('veo ves ve vemos ven', 'vi', 'vio', 'viendo'),
    'leer': ('leo lees lee leemos leen', 'leí', 'leyó', 'leyendo'), 'pagar': ('pago pagas paga pagamos pagan', 'pagué', 'pagó', 'pagando'),
    'llegar': ('llego llegas llega llegamos llegan', 'llegué', 'llegó', 'llegando'), 'buscar': ('busco buscas busca buscamos buscan', 'busqué', 'buscó', 'buscando'),
    'empezar': ('empiezo empiezas empieza empezamos empiezan', 'empecé', 'empezó', 'empezando'),
    'perder': ('pierdo pierdes pierde perdemos pierden', 'perdí', 'perdió', 'perdiendo'),
    'encontrar': ('encuentro encuentras encuentra encontramos encuentran', 'encontré', 'encontró', 'encontrando'),
    'conducir': ('conduzco conduces conduce conducimos conducen', 'conduje', 'condujo', 'conduciendo'),
    'repetir': ('repito repites repite repetimos repiten', 'repetí', 'repitió', 'repitiendo'),
    'preferir': ('prefiero prefieres prefiere preferimos prefieren', 'preferí', 'prefirió', 'prefiriendo'),
    'recordar': ('recuerdo recuerdas recuerda recordamos recuerdan', 'recordé', 'recordó', 'recordando'),
    'volver': ('vuelvo vuelves vuelve volvemos vuelven', 'volví', 'volvió', 'volviendo'),
    'salir': ('salgo sales sale salimos salen', 'salí', 'salió', 'saliendo'),
    'decir': ('digo dices dice decimos dicen', 'dije', 'dijo', 'diciendo'),
    'conocer': ('conozco conoces conoce conocemos conocen', 'conocí', 'conoció', 'conociendo'),
}
def conj(v):
    if v in IRR:
        pres, py, pe, ger = IRR[v]
        return pres.split(), py, pe, ger
    st, e = v[:-2], v[-2:]
    if e == 'ar':
        return [st + x for x in ('o', 'as', 'a', 'amos', 'an')], st + 'é', st + 'ó', st + 'ando'
    if e == 'er':
        return [st + x for x in ('o', 'es', 'e', 'emos', 'en')], st + 'í', st + 'ió', st + 'iendo'
    return [st + x for x in ('o', 'es', 'e', 'imos', 'en')], st + 'í', st + 'ió', st + 'iendo'

V_INTR = ['comer', 'beber', 'dormir', 'trabajar', 'estudiar', 'descansar', 'viajar', 'jugar', 'bailar', 'nadar',
          'cocinar', 'leer', 'correr', 'caminar', 'aprender', 'signar', 'conducir', 'llegar', 'salir', 'votar',
          'escribir', 'llorar', 'cantar', 'esperar', 'madrugar']
V_FOOD = ['comer', 'comprar', 'cocinar', 'querer', 'necesitar']
V_DRINK = ['beber', 'comprar', 'querer']
V_OBJ = ['comprar', 'buscar', 'perder', 'encontrar', 'necesitar', 'querer', 'vender', 'usar']
V_PERS = ['llamar', 'ayudar', 'visitar', 'esperar', 'conocer', 'invitar', 'entender', 'buscar']

SUBJ = [('yo', 'YO', 0), ('tú', 'TÚ', 1), ('nosotros', 'NOSOTROS', 3)]
G = lambda w: w.upper()

def art(w, g, d=True):
    if w == 'agua':
        return 'el agua' if d else 'agua'
    return (('el ' if g == 'm' else 'la ') if d else ('un ' if g == 'm' else 'una ')) + w
def agree(adj, g):
    if g == 'f' and adj.endswith('o'):
        return adj[:-1] + 'a'
    return adj
def cap(s):
    return s[0].upper() + s[1:]

def person():
    # (sujeto español o '', glosa, índice de conjugación, género)
    r = random.random()
    if r < 0.45:
        s, g, i = random.choice(SUBJ)
        return ('', g, i, 'm')
    w, gen = random.choice(list(PEOPLE.items()))
    pos = random.choice(['mi', 'tu', 'su'])
    return (f'{pos} {w}', f'{pos.upper()} {G(w)}', 2, gen)

def when(past=False):
    r = random.random()
    if r < 0.5:
        return ('', '')
    t = 'ayer' if past and random.random() < 0.6 else random.choice(['hoy', 'mañana', 'day', 'noche', 'tarde'])
    if t == 'day':
        d = random.choice(DAYS)
        return (f'el {d}', G(d))
    if t in ('noche', 'tarde'):
        return (f'por la {t}', G(t))
    return (t, G(t))

def sent(es, lse, q=False):
    es = es.strip().replace('  ', ' ')
    es = cap(es)
    return (('¿' + es + '?') if q else es, ' '.join(lse.split()))

def gen():
    k = random.randrange(26)
    t_es, t_g = when(past=k in (4, 6))
    s_es, s_g, si, sg = person()
    if k == 0:  # querer / tener que / poder + infinitivo
        v = random.choice(V_INTR); mod = random.choice(['querer', 'tener', 'poder'])
        m = conj(mod)[0][si]; mg = {'querer': 'QUERER', 'tener': 'DEBER', 'poder': 'PODER'}[mod]
        return sent(f'{t_es} {s_es} {m} {"que " if mod == "tener" else ""}{v}', f'{t_g} {s_g} {G(v)} {mg}')
    if k == 1:  # no poder / no querer / no saber + infinitivo
        v = random.choice(V_INTR); mod = random.choice(['poder', 'querer', 'saber'])
        return sent(f'{t_es} {s_es} no {conj(mod)[0][si]} {v}', f'{t_es and t_g} {s_g} {G(v)} NO-{G(mod)}')
    if k == 2:  # ir a + infinitivo (futuro, sin IR)
        v = random.choice(V_INTR); t = random.choice(['mañana', 'el lunes', 'esta noche', ''])
        tg = {'mañana': 'MAÑANA', 'el lunes': 'LUNES', 'esta noche': 'NOCHE', '': ''}[t]
        return sent(f'{t} {s_es} {conj("ir")[0][si]} a {v}', f'{tg} {s_g} {G(v)}')
    if k == 3:  # (no) gustar + infinitivo / comida
        neg = random.random() < 0.4
        cl = {0: 'me', 1: 'te', 3: 'nos'}
        if random.random() < 0.5:
            v = random.choice(V_INTR); obj_es, obj_g = v, G(v)
        else:
            w, g = random.choice(list(FOOD.items()) + list(DRINK.items())); obj_es, obj_g = art(w, g), G(w)
        if si == 2:
            pre = f'a {s_es} {"no " if neg else ""}le gusta'
        else:
            pre = f'{"no " if neg else ""}{cl[si]} gusta'
        return sent(f'{pre} {obj_es}', f'{s_g} {obj_g} {"NO-GUSTAR" if neg else "GUSTAR"}')
    if k == 4:  # comer / beber / comprar algo, presente o pasado
        if random.random() < 0.6:
            v = random.choice(V_FOOD); w, g = random.choice(list(FOOD.items()))
        else:
            v = random.choice(V_DRINK); w, g = random.choice(list(DRINK.items()))
        past = t_es == 'ayer'
        form = (conj(v)[1] if si == 0 else conj(v)[2] if si == 2 else conj(v)[0][si]) if past else conj(v)[0][si]
        if past and si in (1, 3):
            t_es, t_g = ('hoy', 'HOY')
        o = w if (w in DRINK or random.random() < 0.5) else art(w, g, False)
        return sent(f'{t_es} {s_es} {form} {o}', f'{t_g} {s_g} {G(w)} {G(v)}')
    if k == 5:  # objeto: tener / necesitar / perder / buscar…
        v = random.choice(V_OBJ + ['tener']); w, g = random.choice(list(OBJ.items()))
        neg = random.random() < 0.3
        o = art(w, g, False) if v in ('tener', 'necesitar', 'querer', 'comprar', 'vender', 'usar') else (random.choice(['mi ', 'tu ', 'su ']) + w)
        og = G(w) if not o.startswith(('mi ', 'tu ', 'su ')) else o.split()[0].upper() + ' ' + G(w)
        if neg and v == 'tener':
            return sent(f'{t_es} {s_es} no {conj(v)[0][si]} {w}', f'{t_g} {s_g} {G(w)} NO-TENER')
        if neg and v == 'necesitar':
            return sent(f'{t_es} {s_es} no {conj(v)[0][si]} {o}', f'{t_g} {s_g} {og} NO-NECESITAR')
        if neg:
            return sent(f'{t_es} {s_es} no {conj(v)[0][si]} {o}', f'{t_g} {s_g} {og} {G(v)} NO')
        return sent(f'{t_es} {s_es} {conj(v)[0][si]} {o}', f'{t_g} {s_g} {og} {G(v)}')
    if k == 6:  # ir a un lugar
        w, g = random.choice(list(PLACE.items()))
        dest = 'a casa' if w == 'casa' else ('al ' + w if g == 'm' else 'a la ' + w)
        if t_es == 'ayer':
            f = {0: 'fui', 1: 'fuiste', 2: 'fue', 3: 'fuimos'}[si]
        else:
            f = conj('ir')[0][si]
        return sent(f'{t_es} {s_es} {f} {dest}', f'{t_g} {s_g} {G(w)} IR')
    if k == 7:  # estar en un lugar
        w, g = random.choice(list(PLACE.items()))
        loc = 'en casa' if w == 'casa' else ('en el ' + w if g == 'm' else 'en la ' + w)
        f = ['estoy', 'estás', 'está', 'estamos'][si]
        return sent(f'{t_es} {s_es} {f} {loc}', f'{t_g} {s_g} {G(w)}')
    if k == 8:  # estado
        a = random.choice(ADJ_STATE); f = ['estoy', 'estás', 'está', 'estamos'][si]
        a2 = agree(a, sg) if si == 2 else (a + 's' if si == 3 else a)
        neg = random.random() < 0.25
        return sent(f'{t_es} {s_es} {"no " if neg else ""}{f} {a2}', f'{t_g} {s_g} {G(a)}{" NO" if neg else ""}')
    if k == 9:  # carácter
        a = random.choice(ADJ_CHAR); w, g = random.choice(list(PEOPLE.items())); pos = random.choice(['mi', 'tu', 'su'])
        return sent(f'{pos} {w} es muy {agree(a, g)}', f'{pos.upper()} {G(w)} {G(a)} MUCHO')
    if k == 10:  # cosa + adjetivo / color
        w, g = random.choice(list(OBJ.items())); pos = random.choice(['mi', 'tu', 'su'])
        a = random.choice(COLOR + ADJ_THING)
        return sent(f'{pos} {w} es {agree(a, g)}', f'{pos.upper()} {G(w)} {G(a)}')
    if k == 11:  # ¿dónde está…?
        w, g = random.choice(list(OBJ.items()) + list(PLACE.items())); pos = random.choice(['mi', 'tu', 'el'])
        o = (f'{pos} {w}' if pos != 'el' else art(w, g))
        og = (f'{pos.upper()} {G(w)}' if pos != 'el' else G(w))
        return sent(f'dónde está {o}', f'{og} DÓNDE', q=True)
    if k == 12:  # hay / no hay … en …
        w, g = random.choice(list(OBJ.items()) + list(ANIMAL.items())); p, pg = random.choice(list(PLACE.items()))
        loc = 'en casa' if p == 'casa' else ('en el ' + p if pg == 'm' else 'en la ' + p)
        if random.random() < 0.3:
            return sent(f'no hay {w} {loc}', f'{G(p)} {G(w)} NO-HABER')
        return sent(f'hay {art(w, g, False)} {loc}', f'{G(p)} {G(w)} HABER')
    if k == 13:  # preguntas qu-
        v = random.choice(V_INTR); q = random.choice(['qué quieres', 'dónde vas a', 'cuándo vas a', 'por qué quieres', 'quién va a'])
        if q == 'qué quieres':
            vv = random.choice(['comer', 'beber', 'comprar', 'cocinar', 'leer'])
            return sent(f'qué quieres {vv}', f'TÚ {G(vv)} QUERER QUÉ', q=True)
        if q == 'dónde vas a':
            return sent(f'dónde vas a {v}', f'TÚ {G(v)} DÓNDE', q=True)
        if q == 'cuándo vas a':
            return sent(f'cuándo vas a {v}', f'TÚ {G(v)} CUÁNDO', q=True)
        if q == 'por qué quieres':
            return sent(f'por qué quieres {v}', f'TÚ {G(v)} QUERER POR-QUÉ', q=True)
        return sent(f'quién va a {v}', f'{G(v)} QUIÉN', q=True)
    if k == 14:  # pregunta sí/no
        v = random.choice(V_INTR)
        return sent(f'{t_es} quieres {v}', f'{t_g} TÚ {G(v)} QUERER', q=True)
    if k == 15:  # acabar de + inf = YA
        v = random.choice(V_INTR); f = conj('acabar')[0][si]
        return sent(f'{s_es} {f} de {v}', f'{s_g} {G(v)} YA')
    if k == 16:  # hay que + inf = NECESITAR
        v = random.choice(V_INTR + ['comprar pan', 'pagar', 'esperar'])
        vs = v.split(); vg = ' '.join(G(x) for x in reversed(vs)) if len(vs) > 1 else G(v)
        return sent(f'{t_es} hay que {v}', f'{t_g} {vg} NECESITAR')
    if k == 17:  # tener ganas de = APETECER
        v = random.choice(V_INTR)
        return sent(f'{s_es} {conj("tener")[0][si]} ganas de {v}', f'{s_g} {G(v)} APETECER')
    if k == 18:  # volver a / dejar de / empezar a / soler / seguir
        v = random.choice(V_INTR); a = random.choice(['volver', 'dejar', 'empezar', 'soler', 'seguir'])
        if a == 'seguir':
            return sent(f'{t_es} {s_es} {["sigo", "sigues", "sigue", "seguimos"][si]} {conj(v)[3]}', f'{t_g} {s_g} {G(v)} SEGUIR')
        if a == 'soler':
            return sent(f'{s_es} {["suelo", "sueles", "suele", "solemos"][si]} {v}', f'{s_g} {G(v)} SOLER')
        prep = {'volver': 'a', 'dejar': 'de', 'empezar': 'a'}[a]
        return sent(f'{t_es} {s_es} {conj(a)[0][si]} {prep} {v}', f'{t_g} {s_g} {G(v)} {G(a)}')
    if k == 19:  # llamar / ayudar a una persona
        v = random.choice(V_PERS); w, g = random.choice(list(PEOPLE.items())); pos = random.choice(['mi', 'tu', 'su'])
        if si == 2:
            s_es, s_g, si = ('', 'YO', 0)
        return sent(f'{t_es} {s_es} {conj(v)[0][si]} a {pos} {w}', f'{t_g} {s_g} {pos.upper()} {G(w)} {G(v)}')
    if k == 20:  # vivir en un país
        c = random.choice(COUNTRY)
        return sent(f'{s_es} {conj("vivir")[0][si]} en {c}', f'{s_g} {G(c)} VIVIR')
    if k == 21:  # caer bien / mal
        w, g = random.choice(list(PEOPLE.items())); pos = random.choice(['mi', 'tu', 'su']); b = random.random() < 0.5
        return sent(f'{pos} {w} me cae {"bien" if b else "mal"}', f'{pos.upper()} {G(w)} YO {"GUSTAR" if b else "NO-GUSTAR"}')
    if k == 22:  # tener + animal
        w, g = random.choice(list(ANIMAL.items()))
        return sent(f'{s_es} {conj("tener")[0][si]} {art(w, g, False)}', f'{s_g} {G(w)} TENER')
    if k == 23:  # condicional
        v1 = random.choice(['llueve', 'hace frío', 'hace calor', 'hace sol']); v2 = random.choice(V_INTR)
        g1 = {'llueve': 'LLOVER', 'hace frío': 'FRÍO', 'hace calor': 'CALOR', 'hace sol': 'SOL'}[v1]
        f = conj(v2)[0][3]
        return sent(f'si mañana {v1}, no {f}', f'SI MAÑANA {g1}, NOSOTROS {G(v2)} NO')
    if k == 24:  # hacer + sustantivo (elecciones de Cal y del DILSE)
        h = conj('hacer')[0][si]
        c = random.choice([('la cama', 'CAMA PREPARAR'), ('la compra', 'COMPRAR'), ('deporte', 'DEPORTE'),
                           ('la comida', 'COCINAR'), ('una foto', 'FOTO'), ('los deberes', 'DEBERES'), ('cola', 'COLA')])
        return sent(f'{t_es} {s_es} {h} {c[0]}', f'{t_g} {s_g} {c[1]}')
    if k == 25:  # dar clase = ENSEÑAR
        w, g = random.choice(list(PLACE.items()))
        if w in ('casa', 'clase', 'trabajo', 'fiesta', 'reunión', 'playa', 'montaña', 'cocina'):
            w, g = 'colegio', 'm'
        loc = 'en el ' + w if g == 'm' else 'en la ' + w
        return sent(f'{t_es} {s_es} {["doy", "das", "da", "damos"][si]} clase {loc}', f'{t_g} {s_g} {G(w)} ENSEÑAR')

seen, out = set(), []
tries = 0
while len(out) < N and tries < N * 20:
    tries += 1
    r = gen()
    if not r or r[0].lower() in seen:
        continue
    seen.add(r[0].lower())
    out.append(r)
for es, lse in out:
    print(f'{es}\t{lse}')
