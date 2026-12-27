"""Frases de práctica con las formas que votó Cal (pares_11 y pares_12), con otras palabras.
Uso: python3 training/generar_votos.py > frases.tsv; node training/check.js frases.tsv informe.json;
python3 training/generar_votos.py informe.json > training/pares_votos.tsv
Las reglas de la app (función voted) ya dan la respuesta votada para cada forma, así que la glosa sale de ellas."""
import json, re, sys, random
random.seed(27)
c = random.choice
PLACE = ['Madrid', 'Sevilla', 'Londres', 'París', 'Italia', 'Portugal', 'Barcelona', 'Francia', 'Valencia']
GO = ['a la playa', 'al parque', 'al cine', 'al médico', 'a Madrid', 'al supermercado', 'a la montaña', 'al hospital', 'a Sevilla']
FOOD = [('la', 'carne'), ('el', 'pescado'), ('el', 'té'), ('el', 'café'), ('la', 'leche'), ('el', 'agua'), ('la', 'cerveza'), ('el', 'pan'), ('la', 'sopa'), ('el', 'arroz'), ('el', 'queso'), ('la', 'fruta')]
OBJ = [('el', 'libro'), ('el', 'coche'), ('la', 'casa'), ('el', 'móvil'), ('la', 'silla'), ('el', 'paraguas'), ('la', 'cámara'), ('el', 'abrigo'), ('la', 'bicicleta'), ('el', 'ordenador')]
FAM = ['mi hermano', 'mi hermana', 'mi madre', 'mi padre', 'mi amigo', 'mi amiga', 'mi vecino', 'mi jefe', 'mi abuela', 'mi novio', 'mi hijo', 'mi hija', 'mi profesor']
ADJ = ['cansado', 'enfermo', 'triste', 'nervioso', 'contento', 'enfadado']
FEM = {'mi hermana', 'mi madre', 'mi amiga', 'mi abuela', 'mi hija'}
NUM = ['dos', 'tres', 'cuatro', 'cinco', 'seis', 'siete', 'ocho', 'nueve', 'diez']
GER = [('aprendiendo', 'lengua de signos'), ('estudiando', 'medicina'), ('viviendo', 'en Madrid'), ('trabajando', 'en el hospital'), ('estudiando', 'italiano'), ('viviendo', 'en Barcelona'), ('trabajando', 'en el banco'), ('aprendiendo', 'a cocinar'), ('buscando', 'trabajo')]
INF = ['nadar', 'conducir', 'viajar', 'bailar', 'cocinar', 'trabajar', 'estudiar', 'descansar']
PRES1 = ['estudio', 'trabajo', 'leo', 'descanso', 'cocino', 'bebo café', 'como fruta', 'estudio lengua de signos', 'llamo a mi madre']
CAUSE = ['estoy enfermo', 'estoy cansado', 'llueve', 'es tarde', 'tengo hambre', 'tengo frío', 'tengo fiebre', 'mi novio es sordo', 'mi hijo está enfermo', 'no tengo dinero', 'mañana trabajo']
EFF = ['no voy a la playa', 'voy al médico', 'me voy a casa', 'estoy triste', 'no trabajo', 'estudio lengua de signos', 'estoy nervioso', 'no como', 'quiero dormir', 'estoy contento']
ANI = ['perro', 'gato', 'ratón', 'conejo', 'niño', 'policía']
def two(L):
    a, b = random.sample(L, 2); return a, b
este = {'el': 'este', 'la': 'esta'}
def bebe():
    return c([f for f in FOOD])
F = [
 lambda: (lambda a, b: f'El {a} persigue al {b}')(*two(ANI)),
 lambda: f'{c(FAM).capitalize()} me dio {c(["un libro", "un regalo", "dinero", "una flor", "un paraguas", "una silla"])}',
 lambda: f'Nunca {c(["he", "hemos"])} estado en {c(PLACE)}',
 lambda: f'Cuando llegué a casa, {c(FAM)} ya estaba {c(["durmiendo", "comiendo", "cenando", "trabajando"])}',
 lambda: f'Si no hubiera llovido, habríamos ido {c(GO)}',
 lambda: f'Aunque {c(CAUSE)}, {c(["voy a trabajar", "voy a estudiar", "quiero salir", "voy a la playa", "voy al cine"])}',
 lambda: (lambda o, p: f'{este[o[0]].capitalize()} {o[1]} es {o[0]} mejor de {p}')(c([('el', 'restaurante'), ('el', 'hotel'), ('el', 'médico'), ('el', 'hospital'), ('la', 'playa'), ('la', 'escuela')]), c(PLACE)),
 lambda: (lambda o: f'¿De quién es {este[o[0]]} {o[1]}?')(c(OBJ)),
 lambda: (lambda a, b: f'No quiero {a[1]}, sino {b[1]}')(*two(FOOD)),
 lambda: f'Cada día {c(PRES1)}',
 lambda: f'{c(PRES1).capitalize()} todos los días',
 lambda: (lambda g: f'Llevo {c(NUM)} {c(["años", "meses", "semanas"])} {g[0]} {g[1]}')(c(GER)),
 lambda: f'Dile a tu {c(["hermano", "hermana", "madre", "padre", "amigo", "amiga", "jefe", "vecino"])} que me llame',
 lambda: (lambda a, b: f'¿Prefieres {a[1]} o {b[1]}?')(*two(FOOD)),
 lambda: f'¿Has comido alguna vez {c(["paella", "queso", "pescado", "carne", "arroz", "fruta"])}?',
 lambda: f'¿Has estado alguna vez en {c(PLACE)}?',
 lambda: f'Quizás vaya {c(GO)}',
 lambda: (lambda o: f'Se me ha olvidado {o[0]} {o[1]} en {c(["casa", "el autobús", "el hospital", "el trabajo", "el tren", "el restaurante"])}')(c([o for o in OBJ if o[1] not in ('casa', 'coche')])),
 lambda: f'Me da miedo {c(INF)}{c(["", "", " de noche"])}',
 lambda: f'{c(["El tren", "El autobús", "El avión"])} {c(["sale", "llega"])} a las {c(NUM[1:])}{c(["", " y media", " y media"])}',
 lambda: f'Solo he {c(["dormido", "trabajado", "estudiado", "descansado"])} {c(NUM[:6])} {c(["horas", "horas", "días"])}',
 lambda: (lambda f: f'Se nos ha acabado {f[0]} {f[1]}')(bebe()),
 lambda: (lambda a, b: f'No tengo ni {a} ni {b}')(*two(['dinero', 'tiempo', 'coche', 'trabajo', 'perro', 'gato', 'casa', 'ordenador', 'móvil'])),
 lambda: f'Mi {c(["hijo", "hija", "hermano", "hermana"])} está a punto de cumplir {c(NUM[2:] + ["veinte", "treinta"])} años',
 lambda: f'Me gustaría {c(["vivir cerca del mar", "vivir en Madrid", "vivir en Italia", "vivir cerca del parque", "viajar a París", "viajar a Portugal", "aprender lengua de signos", "aprender italiano", "ser médico", "comprar una casa", "cenar pescado", "descansar"])}',
 lambda: (lambda a, b: f'Cuanto más {a}, más {b}')(*two(['estudio', 'aprendo', 'trabajo', 'gano', 'duermo', 'como', 'leo'])),
 lambda: (lambda o: f'{este[o[0]].capitalize()} {o[1]} está demasiado {o[2]}')(c([('el', 'café', 'caliente'), ('la', 'sopa', 'caliente'), ('el', 'té', 'caliente'), ('la', 'leche', 'caliente'), ('la', 'sopa', 'fría'), ('el', 'agua', 'fría'), ('el', 'té', 'frío')])),
 lambda: (lambda o: f'{este[o[0]].capitalize()} {o[1]} es demasiado {o[2]}')(c([('el', 'hotel', 'caro'), ('la', 'casa', 'cara'), ('el', 'coche', 'caro'), ('la', 'casa', 'pequeña'), ('el', 'coche', 'pequeño'), ('el', 'abrigo', 'grande')])),
 lambda: f'Antes {c(["fumaba", "bebía", "trabajaba", "estudiaba", "nadaba", "bailaba", "cocinaba", "conducía"])}, pero ya no',
 lambda: f'Tengo dos {c(["hermanos", "hijos", "amigos", "vecinos"])}, uno {c(["sordo", "alto", "grande"])} y otro {c(["oyente", "bajo", "pequeño"])}',
 lambda: f'No hace falta que {c(["vengas", "esperes", "pagues", "cocines", "trabajes", "llames", "conduzcas", "estudies"])}',
 lambda: f'Es la primera vez que {c(["vengo aquí", "como paella", "viajo a Italia", "voy a Londres", "conduzco", "cocino pescado", "bebo cerveza", "voy a Madrid"])}',
 lambda: f'{c(EFF).capitalize()} porque {c(CAUSE)}',
 lambda: f'{c(EFF).capitalize()} porque {c(CAUSE)}',
 lambda: (lambda p, a: f'{p.capitalize()} está {a[:-1] + "a" if a[-1] == "o" and p in FEM else a}')(c(FAM), c(["triste", "contento", "nervioso", "cansado"])) + f' porque {c(["tiene hambre", "no tiene trabajo", "su perro murió", "mañana trabaja", "su hijo está enfermo", "tiene fiebre"])}',
 lambda: f'Me han dicho que {c(["estás enfermo", "estás triste", "tu madre está enferma", "tu hermano está enfermo", "tu hermana está triste", "tu padre está nervioso", "vives en Madrid", "vives en Sevilla", "trabajas en el hospital", "tu hijo está enfermo"])}',
 lambda: f'Me he equivocado de {c(["autobús", "tren", "número", "día", "hora", "casa"])}',
 lambda: f'¿Cuánto tiempo llevas en {c(PLACE + ["España", "el hospital"])}?',
 lambda: (lambda g: f'¿Cuánto tiempo llevas {g[0]} {g[1]}?')(c(GER)),
 lambda: (lambda o: f'{o[0].capitalize()} {o[1]} es de {c(FAM)}')(c(OBJ)),
 lambda: f'{c(["Trabajo", "Estudio"])} de {c(["lunes a viernes", "lunes a jueves", "martes a sábado", "miércoles a domingo"])}',
]
if len(sys.argv) > 1:  # informe de check.js: la respuesta de las reglas pasa a ser la glosa, con las comas de las votadas
    print('# Generadas por generar_votos.py con las formas que votó Cal (2026-12-27); solo para entrenar')
    for r in json.load(open(sys.argv[1], encoding='utf-8')):
        g = r['rules']
        if re.search(r'no (tengo|tiene)', r['es'], re.I): g = g.replace('NO-HAY', 'NO-TENER')
        g = re.sub(r' (DA-IGUAL|POR-QUÉ) (?=.)', r', \1, ', g)
        for a in (r' (YO MIEDO)$', r' (YO SABER YA)$', r' (AHORA NO)$', r'(?<=NO) (NOSOTROS)', r' (UNO)\b', r' (ÉL YO LLAMAR)$', r'(?<=MÁS) (\S+ MÁS)$', r'(?<= NO) (\S+ SÍ)$', r'(?<=NO-TENER) (\S+ NO-TENER)$', r'(?<=CASA LLEGAR) (MI)'):
            g = re.sub(a, r', \1', g)
        print(r['es'] + '\t' + g)
    sys.exit()
seen = set()
for f in F:
    n = 0
    for _ in range(200):
        s = f()
        if s not in seen:
            seen.add(s); n += 1; print(s + '\tX')
        if n == 16: break
