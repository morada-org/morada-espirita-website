# Gera calendario-2027-mesa.pdf (capa, ano, 12 meses, janeiro/2028 e Pai Nosso; A5 deitado, 3mm de sangria). Requer Pillow e Google Chrome.
#   python3 instagram-posts/calendario-2027/gerar.py
import calendar, pathlib, subprocess
from PIL import Image, ImageFilter

AQUI = pathlib.Path(__file__).resolve().parent
MOSAICOS = AQUI.parent / 'assets/images/jesus'
A, B, C, D = ('jesus.png', 'Colagem Devocional da Vida de Jesus.png',
              'Jesus em Dez Momentos Sagrados.png', 'Colagem Cinemática da Jornada de Jesus.png')

# Calhas brancas de cada mosaico (x das colunas, y da fileira), medidas à mão.
CALHAS = {A: ([193, 377, 561, 753], 818), B: ([207, 409, 612, 823], 767),
          C: ([211, 413, 611, 815], 767), D: ([219, 416, 610, 810], 727)}

def painel(mosaico, i, nome):
    img = Image.open(MOSAICOS / mosaico).convert('RGB')
    xs, y = CALHAS[mosaico]
    cols = [0, *xs, img.width]
    x0, x1 = cols[i % 5], cols[i % 5 + 1]
    y0, y1 = (0, y) if i < 5 else (y, img.height)
    # margem de 5px para não sobrar calha branca nas bordas
    p = img.crop((x0 + 5, y0 + 5, x1 - 5, y1 - 5))
    p = p.resize((p.width * 4, p.height * 4), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
    p.save(AQUI / 'img' / f'{nome}.jpg', quality=92)
    return f'img/{nome}.jpg'

# (mês, mosaico, painel, trecho NVI, referência, datas)
MESES = [
 ('Janeiro', D, 1, '“Eu sou a luz do mundo. Quem me segue, nunca andará em trevas, mas terá a luz da vida”.', 'João 8.12', {1:'Confraternização Universal'}),
 ('Fevereiro', B, 1, '“Sigam-me, e eu os farei pescadores de homens”.', 'Mateus 4.19', {9:'Carnaval'}),
 ('Março', C, 8, '“Por que vocês estão procurando entre os mortos aquele que vive? Ele não está aqui! Ressuscitou!”', 'Lucas 24.5-6', {26:'Sexta-feira Santa',28:'Páscoa'}),
 ('Abril', D, 7, '“Deixo-lhes a paz; a minha paz lhes dou. Não a dou como o mundo a dá. Não se perturbe o seu coração, nem tenham medo.”', 'João 14.27', {21:'Tiradentes'}),
 ('Maio', B, 4, '“Um novo mandamento lhes dou: Amem-se uns aos outros. Como eu os amei, vocês devem amar-se uns aos outros.”', 'João 13.34', {1:'Dia do Trabalho',9:'Dia das Mães',27:'Corpus Christi'}),
 ('Junho', B, 6, '“Vejam como crescem os lírios do campo. Eles não trabalham nem tecem. Contudo, eu lhes digo que nem Salomão, em todo o seu esplendor, vestiu-se como um deles.”', 'Mateus 6.28-29', {}),
 ('Julho', C, 6, '“Pois eu tive fome, e vocês me deram de comer; tive sede, e vocês me deram de beber; fui estrangeiro, e vocês me acolheram.”', 'Mateus 25.35', {9:'Revolução Constitucionalista'}),
 ('Agosto', C, 9, '“Eu sou o bom pastor; conheço as minhas ovelhas, e elas me conhecem.”', 'João 10.14', {8:'Dia dos Pais'}),
 ('Setembro', A, 0, '“Venham a mim, todos os que estão cansados e sobrecarregados, e eu lhes darei descanso.”', 'Mateus 11.28', {7:'Independência'}),
 ('Outubro', A, 4, '“Deixem vir a mim as crianças e não as impeçam; pois o Reino dos céus pertence aos que são semelhantes a elas”.', 'Mateus 19.14', {12:'N. Sra. Aparecida',29:'Aniversário da Morada'}),
 ('Novembro', A, 5, '“Não se perturbe o coração de vocês. Creiam em Deus; creiam também em mim. Na casa de meu Pai há muitos aposentos.”', 'João 14.1-2', {2:'Finados',15:'Proclamação da República',20:'Consciência Negra'}),
 ('Dezembro', B, 2, '“Não tenham medo. Estou lhes trazendo boas novas de grande alegria, que são para todo o povo: Hoje, na cidade de Davi, lhes nasceu o Salvador, que é Cristo, o Senhor.”', 'Lucas 2.10-11', {8:'N. Sra. da Conceição',25:'Natal'}),
]
FOCO = [70, 20, 50, 50, 30, 5, 10, 0, 0, 70, 65, 40]
CAPA = [(C, 1), (C, 9), (D, 9)]
FERIADOS_NAO = {'Dia das Mães', 'Dia dos Pais', 'Aniversário da Morada', 'Carnaval', 'Corpus Christi', 'Páscoa'}

CSS = """
/* A5 deitado (210×148) + 3mm de sangria. Wire-o: 10mm no topo, sem texto nem rosto. */
@font-face{font-family:Halimun;src:url('../assets/fonts/halimun.ttf')}
@page{size:216mm 154mm;margin:0}
*{margin:0;padding:0;box-sizing:border-box}
body{font-family:Archivo,sans-serif;color:#271922;-webkit-print-color-adjust:exact;print-color-adjust:exact}
section{width:216mm;height:154mm;overflow:hidden;position:relative;break-after:page;background:#fff;display:flex}
.foto{width:58mm;height:154mm;object-fit:cover;flex:none}
.lado{flex:1;min-width:0;padding:17mm 11mm 9mm 8mm;display:grid;grid-template-columns:54mm 1fr;column-gap:7mm}
.texto,.cal{display:flex;flex-direction:column;min-height:0}
h2{font:500 27pt/1 Aleo,serif;color:#002e5a;letter-spacing:-.02em}
.ano{font-size:9pt;letter-spacing:.3em;color:#a01560;font-weight:600;margin-top:2mm}
.verso{flex:1;display:flex;flex-direction:column;justify-content:center}
.fio{width:12mm;height:.7mm;background:#e652a3;margin-bottom:4mm;flex:none}
blockquote{font:italic 400 13pt/1.4 Aleo,serif;color:#002e5a;text-wrap:pretty}
cite{display:block;margin-top:3mm;font-style:normal;font-weight:600;font-size:10.5pt;color:#a01560}
table{width:100%;border-collapse:collapse;table-layout:fixed;text-align:center}
th{font-size:8pt;font-weight:600;letter-spacing:.08em;color:#6d5d67;height:8mm;border-bottom:.3mm solid #e5dade}
td{height:13.5mm;font-size:15pt}
.v{color:#a01560;font-weight:600}
.fora{color:#c2b9be}
.m span{display:inline-block;width:9mm;line-height:9mm;border:.4mm solid #e652a3;border-radius:50%}
.datas{font-size:8.5pt;line-height:1.55;color:#6d5d67}
.datas b{color:#a01560;font-weight:600;margin-right:1.5mm}
.ass{font:11pt/1.55 Halimun,cursive;color:#6d5d67;text-align:right;margin-top:auto}
.anual{flex:1;padding:16mm 11mm 8mm;display:grid;grid-template-columns:repeat(4,1fr);grid-template-rows:9mm repeat(3,1fr);column-gap:7mm}
.anual header{grid-column:1/-1;display:flex;justify-content:space-between;align-items:flex-start}
.anual h2{font-size:19pt}
.anual header .ass{font-size:8pt;margin:0;line-height:1.5}
.anual h3{font:500 11pt/1 Aleo,serif;color:#002e5a;margin-bottom:1mm}
.anual th{font-size:6pt;letter-spacing:0;height:4mm}
.anual td{height:4.7mm;font-size:8pt}
.anual .m span{width:4.4mm;line-height:4.2mm;border-width:.25mm}
.oracao{flex:1;padding:17mm 11mm 9mm 9mm;display:flex;flex-direction:column}
.oracao h2{font-size:23pt}
.oracao .prece{flex:1;display:flex;flex-direction:column;justify-content:center;font:italic 400 13.5pt/1.55 Aleo,serif;color:#002e5a}
.oracao .rodape{display:flex;justify-content:space-between;align-items:flex-end}
.oracao cite{margin:0}
.faixa{display:flex;gap:1mm;width:133mm;height:154mm;flex:none}
.faixa img{flex:1;min-width:0;height:100%;object-fit:cover}
.titulo{flex:1;padding:10mm 5mm 0 2mm;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center}
.titulo p{font-size:8.5pt;font-weight:600;letter-spacing:.24em;color:#a01560}
.titulo h1{font:500 31pt/1.15 Aleo,serif;color:#002e5a;letter-spacing:-.02em;margin:4mm 0 6mm}
.titulo .ass{text-align:center;font-size:12.5pt;white-space:nowrap;margin-top:0}
.titulo .fio{margin:0 0 6mm}
"""

def grade(m, datas, ano=2027):
    linhas = ''
    for sem in calendar.Calendar(firstweekday=6).monthdatescalendar(ano, m):
        linhas += '<tr>'
        for i, dia in enumerate(sem):
            d = dia.day
            if dia.month != m:  # dias do mês anterior e seguinte
                linhas += f'<td class="fora"><span>{d}</span></td>'
                continue
            nome = datas.get(d)
            cls = 'v' if i == 0 or (nome and nome not in FERIADOS_NAO) or nome == 'Páscoa' else ''
            if nome: cls += ' m'
            linhas += f'<td class="{cls}"><span>{d}</span></td>'
        linhas += '</tr>'
    cab = ''.join(f'<th>{d}</th>' for d in ('DOM','SEG','TER','QUA','QUI','SEX','SÁB'))
    return f'<table><tr>{cab}</tr>{linhas}</table>'

ASS = '<div class="ass">Morada Espírita<br>Professor Lairi Hans</div>'
fotos = ''.join(f'<img src="{painel(mo, i, f"capa-{n}")}">' for n, (mo, i) in enumerate(CAPA))
paginas = [f'<section><div class="faixa">{fotos}</div><div class="titulo"><p>PALAVRAS DE JESUS</p>'
           f'<h1>Calendário<br>2027</h1><div class="fio"></div>{ASS}</div></section>']
for m, (nome, mo, i, verso, ref, datas) in enumerate(MESES, 1):
    lista = ''.join(f'<div><b>{d:02d}</b>{t}</div>' for d, t in sorted(datas.items()))
    paginas.append(f'<section><img class="foto" style="object-position:50% {FOCO[m-1]}%" src="{painel(mo, i, f"mes-{m:02d}")}">'
        f'<div class="lado"><div class="texto"><h2>{nome}</h2><div class="ano">2027</div>'
        f'<div class="verso"><div class="fio"></div><blockquote>{verso}</blockquote><cite>{ref} · NVI</cite></div>'
        f'<div class="datas">{lista}</div></div><div class="cal">{grade(m, datas)}{ASS}</div></div></section>')

# visão do ano, logo depois da capa
minis = ''.join(f'<div><h3>{nome}</h3>{grade(m, datas).replace("SÁB", "S").replace("DOM", "D").replace("SEG", "S").replace("TER", "T").replace("QUA", "Q").replace("QUI", "Q").replace("SEX", "S")}</div>'
                for m, (nome, _, _, _, _, datas) in enumerate(MESES, 1))
paginas.insert(1, f'<section><div class="anual"><header><h2>2027</h2>{ASS}</header>{minis}</div></section>')

# janeiro de 2028
paginas.append(f'<section><img class="foto" style="object-position:50% 40%" src="{painel(C, 2, "jan-2028")}">'
    f'<div class="lado"><div class="texto"><h2>Janeiro</h2><div class="ano">2028</div>'
    f'<div class="verso"><div class="fio"></div><blockquote>“E eu estarei sempre com vocês, até o fim dos tempos”.</blockquote><cite>Mateus 28.20 · NVI</cite></div>'
    f'<div class="datas"><div><b>01</b>Confraternização Universal</div></div></div>'
    f'<div class="cal">{grade(1, {1: "Confraternização Universal"}, 2028)}{ASS}</div></div></section>')

# Pai Nosso (Mateus 6.9-13, mesmo texto do post-19)
PRECE = ['“Pai nosso, que estás nos céus!', 'Santificado seja o teu nome.', 'Venha o teu Reino;', 'seja feita a tua vontade,',
         'assim na terra como no céu.', 'Dá-nos hoje o nosso pão de cada dia.', 'Perdoa as nossas dívidas,',
         'assim como perdoamos aos nossos devedores.', 'E não nos deixes cair em tentação,', 'mas livra-nos do mal,',
         'porque teu é o Reino, o poder e a glória para sempre. Amém.”']
paginas.append(f'<section><img class="foto" style="object-position:50% 50%" src="{painel(A, 2, "pai-nosso")}">'
    f'<div class="oracao"><h2>Pai Nosso</h2><div class="prece">{"".join(f"<div>{l}</div>" for l in PRECE)}</div>'
    f'<div class="rodape"><cite>Mateus 6.9-13 · NVI</cite>{ASS}</div></div></section>')

FONTES = 'https://fonts.googleapis.com/css2?family=Aleo:ital,wght@0,400;0,500;1,400&family=Archivo:wght@400;500;600&display=swap'
html = AQUI / 'calendario.html'
html.write_text(f'<!doctype html><meta charset="utf-8"><link href="{FONTES}" rel="stylesheet"><style>{CSS}</style>{"".join(paginas)}', encoding='utf-8')
pdf = AQUI / 'calendario-2027-mesa.pdf'
subprocess.run(['/Applications/Google Chrome.app/Contents/MacOS/Google Chrome', '--headless=new', '--disable-gpu',
    '--allow-file-access-from-files', '--no-pdf-header-footer', '--virtual-time-budget=10000',
    f'--print-to-pdf={pdf}', html.as_uri()], check=True, capture_output=True)
print(pdf)
