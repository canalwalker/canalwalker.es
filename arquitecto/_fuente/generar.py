#!/usr/bin/env python3
"""Genera la sección /arquitecto/ de canalwalker.es a partir de proyectos.json
y de las fotos de arquitecto/img/<id>/ (01.jpg, 02.jpg... y sus miniaturas _t.jpg).
Uso:  python3 arquitecto/_fuente/generar.py"""
import json, os, re, html
from pathlib import Path
A = Path(__file__).resolve().parent.parent
P = json.load(open(A/'_fuente'/'proyectos.json', encoding='utf-8'))
e = html.escape
CATS = {'obra-nueva':'Obra nueva','rehabilitacion':'Rehabilitación','urbanizacion':'Urbanización','estudios':'Estudios y concursos'}
COLS = ['var(--r)','var(--y)','var(--g)']

def fotos(pid):
    d = A/'img'/pid
    if not d.is_dir(): return []
    return sorted(f.stem for f in d.glob('[0-9][0-9].jpg'))

NAV = [('index.html','Inicio'),('obra-nueva.html','Obra nueva'),('rehabilitacion.html','Rehabilitación'),
       ('urbanizacion.html','Urbanización'),('restauracion.html','Restauración'),('diseno.html','Diseño'),
       ('publicaciones.html','Publicaciones'),('arquitecto.html','Arquitecto'),('contacto.html','Contacto')]

def page(fn, title, body, cur=None, depth=0, desc=None):
    r = '../'*depth
    nav = ''.join(f'<a href="{r}{h}"{" aria-current=page" if h==cur else ""}>{t}</a>' for h,t in NAV)
    out = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="format-detection" content="telephone=no, address=no, email=no">
<title>{e(title)} · Rodrigo Canal Arribas, arquitecto</title>
<meta name="description" content="{e(desc or 'Rodrigo Canal Arribas, arquitecto en San Pedro de Latarce (Valladolid): obra nueva, rehabilitación, restauración del patrimonio, urbanismo y diseño.')}">
<link rel="icon" href="{r}../img/logo-canalwalker.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500&family=Cormorant+Garamond:ital,wght@0,400;0,500;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{r}arq.css">
</head>
<body>
<header class="top"><div class="in">
  <a class="marca" href="{r}index.html"><img src="{r}../img/logo-canalwalker.svg" alt=""><span><small>arquitecto</small><b>RODRIGO <i>C</i>ANAL ARRIBAS</b></span></a>
  <nav class="menu" aria-label="Secciones">{nav}</nav>
</div></header>
<main>
{body}
</main>
<footer><div class="in">
  <a href="{r}../" class="vuelta"><img src="{r}../img/logo-canalwalker.svg" alt="">canalwalker</a>
  <span class="grow">Plaza Mayor, 3 · 47851 San Pedro de Latarce (Valladolid) · <a href="https://rodrigocanalarribas.wixsite.com/arquitectura">ver la web anterior (Wix)</a></span>
  <span><a href="mailto:canalwalker@gmail.com">canalwalker@gmail.com</a> · 630 11 68 41</span>
</div></footer>
<script src="{r}arq.js" defer></script>
</body>
</html>
'''
    p = A/fn; p.parent.mkdir(parents=True, exist_ok=True); p.write_text(out, encoding='utf-8')

def titulo(p): return f'<span class="ti">{e(p["tipo"])}</span> <b>{e(p["nombre"])}</b>'

def card(p, i, depth=0):
    r = '../'*depth; f = fotos(p['id'])
    img = (f'<img src="{r}img/{p["id"]}/{f[0]}_t.jpg" alt="" loading="lazy">' if f else
           f'<span class="sin" style="--c:{COLS[i%3]}"><svg viewBox="0 0 86 70"><use href="#casa"/></svg></span>')
    meta = ' · '.join(x for x in [p['desc'], p['anio']] if x)
    return (f'<a class="card" data-cat="{p["cat"]}" href="{r}p/{p["id"]}.html"><span class="ph">{img}</span>'
            f'<span class="tx"><span class="nm">{titulo(p)}</span><span class="mt">{e(meta)}</span></span></a>')

SYM = '<svg width="0" height="0" style="position:absolute" aria-hidden="true"><symbol id="casa" viewBox="0 0 86 70"><path d="M6 66V34L30 10l24 24v32" fill="var(--c)" stroke="#20252A" stroke-width="4.5" stroke-linejoin="round" stroke-linecap="round"/><path d="M2 67c28 1 54-1 82 0" stroke="#20252A" stroke-width="4" fill="none" stroke-linecap="round"/></symbol></svg>'

def grid(lst, depth=0): return SYM + '<div class="grid">' + ''.join(card(p,i,depth) for i,p in enumerate(lst)) + '</div>'

# ---------- inicio ----------
byid = {p['id']:p for p in P}
def tile(href, img, t, s, big=False):
    return f'<a class="tile{" big" if big else ""}" href="{href}"><img src="{img}" alt="" loading="lazy"><span><b>{t}</b><small>{s}</small></span></a>'
tiles = [
  tile('p/casa-loos.html','img/casa-loos/01_t.jpg','casa LOOS','vivienda unifamiliar',True),
  tile('restauracion.html','img/_secciones/restauracion_t.jpg','RESTAURACIÓN','restauración arquitectónica'),
  tile('p/parque-san-agustin.html','img/parque-san-agustin/01_t.jpg','parque SAN AGUSTÍN','parque público'),
  tile('p/reforma-atrio14.html','img/reforma-atrio14/01_t.jpg','reforma ATRIO14','reforma de vivienda'),
  tile('publicaciones.html','img/_secciones/publicacion_t.jpg','PUBLICACIONES','investigación'),
  tile('p/casa-jandri.html','img/casa-jandri/01_t.jpg','casa JANDRI','vivienda unifamiliar'),
  tile('p/xanthe-estilistas.html','img/xanthe-estilistas/01_t.jpg','peluquería XANTHE','local comercial'),
  tile('servicios.html','img/_secciones/servicios_t.jpg','SERVICIOS','arquitectura · investigación · diseño'),
  tile('p/reforma-victoria14.html','img/reforma-victoria14/01_t.jpg','reforma VICTORIA14','reforma de vivienda'),
  tile('arquitecto.html','img/_secciones/rodrigo_t.jpg','ARQUITECTO','Rodrigo Canal Arribas'),
  tile('p/casa-ruisma.html','img/casa-ruisma/01_t.jpg','casa RUISMA','vivienda unifamiliar'),
  tile('p/casa-rosso.html','img/casa-rosso/01_t.jpg','casa ROSSO','vivienda unifamiliar'),
  tile('p/casa-luso.html','img/casa-luso/01_t.jpg','casa LUSO','vivienda unifamiliar'),
]
inicio = f'''<section class="intro">
  <p class="kicker">Estudio en San Pedro de Latarce · Valladolid</p>
  <h1>Arquitectura, investigación y diseño</h1>
</section>
<div class="tiles">{''.join(tiles)}</div>
<section class="tres">
  <div style="--c:var(--r)"><h2>Arquitectura</h2><p>Obra nueva, restauraciones, rehabilitaciones, urbanismo, urbanizaciones, informes técnicos, certificaciones energéticas, reparcelaciones, estudios previos…</p><p class="mt">Residencial, agrícola, ganadero, hotelero, restauración, comercio, industria, edificación histórica y patrimonial…</p></div>
  <div style="--c:var(--y)"><h2>Investigación</h2><p>Patrimonio, estudios integrales, dirección de equipos multidisciplinares, catálogos, inventarios, estudios específicos, arqueología urbanística…</p><p class="mt">Pueblos, municipios, comunidades, iglesias, castillos, palacios, monasterios…</p></div>
  <div style="--c:var(--g)"><h2>Diseño</h2><p>Cartelería, folletos, imagen corporativa y de producto, digital, web…</p><p class="mt">Turismo, corporativismo, instituciones públicas…</p></div>
</section>
<section>
  <div class="head"><h2>Proyectos</h2><a class="mas" href="proyectos.html">Ver todos →</a></div>
  {grid([p for p in P if p['cat']!='estudios'][:8])}
</section>'''
page('index.html','Inicio',inicio,'index.html')

# ---------- listados ----------
chips = '<div class="chips"><button class="on" data-f="*">Todos</button>' + ''.join(f'<button data-f="{k}">{v}</button>' for k,v in CATS.items()) + '</div>'
page('proyectos.html','Proyectos',f'<section class="intro"><p class="kicker">Obras y proyectos</p><h1>Proyectos</h1></section>{chips}{grid(P)}','proyectos.html')
intros = {'obra-nueva':'Viviendas unifamiliares y otras construcciones de nueva planta, sobre todo en el entorno rural de Tierra de Campos.',
          'rehabilitacion':'Reformas de viviendas, adaptación de locales y nuevos usos para edificios existentes.',
          'urbanizacion':'Espacios públicos, parques, pavimentos y urbanizaciones.'}
for k in ('obra-nueva','rehabilitacion','urbanizacion'):
    page(f'{k}.html',CATS[k],f'<section class="intro"><p class="kicker">Proyectos</p><h1>{CATS[k]}</h1><p class="lead">{intros[k]}</p></section>{grid([p for p in P if p["cat"]==k])}',f'{k}.html')

# ---------- fichas ----------
for i,p in enumerate(P):
    f = fotos(p['id']); pid = p['id']
    filas = [('Uso',p['desc']),('Año',p['anio']),('Lugar',p['lugar']),('Constructora',p['constructora']),('Estado',p['estado'])] + [('Equipo',x) for x in p['equipo']]
    ficha = ''.join(f'<dt>{k}</dt><dd>{e(v)}</dd>' for k,v in filas if v)
    gal = (''.join(f'<a href="../img/{pid}/{n}.jpg" class="g"><img src="../img/{pid}/{n}_t.jpg" alt="{e(p["tipo"]+" "+p["nombre"])}, foto {j+1}" loading="lazy"></a>' for j,n in enumerate(f))
           if f else '<p class="prox">Fotografías y planos próximamente.</p>')
    hero = f'<img class="hero" src="../img/{pid}/{f[0]}.jpg" alt="">' if f else ''
    prev, nxt = P[i-1], P[(i+1)%len(P)]
    body = f'''<p class="miga"><a href="../proyectos.html">Proyectos</a> / <a href="../{'proyectos' if p['cat']=='estudios' else p['cat']}.html">{CATS[p['cat']]}</a></p>
<section class="pj">
  <div class="pjt"><h1>{titulo(p)}</h1><dl class="ficha">{ficha}</dl></div>
  {hero}
</section>
<div class="gal">{gal}</div>
<nav class="pn"><a href="{prev['id']}.html">← {titulo(prev)}</a><a href="{nxt['id']}.html">{titulo(nxt)} →</a></nav>'''
    cur = p['cat']+'.html' if p['cat']!='estudios' else None
    page(f'p/{pid}.html', f'{p["tipo"]} {p["nombre"]}', body, cur, 1, f'{p["tipo"]} {p["nombre"]}: {p["desc"]}. {p["lugar"]}.')

# ---------- secciones de texto ----------
page('restauracion.html','Restauración',f'''<section class="intro two"><div><p class="kicker">Restauración arquitectónica · investigación · diagnóstico</p><h1>Restauración</h1>
<p class="lead">En colaboración con el estudio del arquitecto Fernando Cobos Guerra he participado en múltiples proyectos de restauración del patrimonio (castillos, murallas, iglesias…), en trabajos de investigación (inventarios, estudios de implantación, publicaciones…) y en la redacción de planes directores de edificios patrimoniales, sobre todo de carácter defensivo, en el ámbito nacional e internacional.</p></div>
<img src="img/_secciones/restauracion.jpg" alt="Plataforma para visitantes en un castillo"></section>
<section class="lista">
<h2>Algunos trabajos con Fernando Cobos Estudio Arquitectura SLP</h2>
<h3>Coautor en estudios de investigación</h3><ul><li><b>2012</b> Castros y recintos de tapial y mampostería encofrada (JCyL); con Fernando Cobos y Javier de Castro.</li></ul>
<h3>Colaborador en la redacción de planes directores</h3><ul>
<li><b>2006</b> Plan Director del Castillo de Osma (Soria).</li><li><b>2007</b> Plan Director de las Murallas de Mansilla de las Mulas (León).</li>
<li><b>2008</b> Plan Director del Castillo de San Pedro de Latarce (Valladolid).</li><li><b>2014</b> Plan Director de las Murallas de Almazán (Soria).</li>
<li><b>2017</b> Plan Director del Castillo de Monteagudo (Murcia).</li></ul>
<h3>Colaborador en estudios de investigación y diagnóstico</h3><ul>
<li><b>2010</b> Inventario de fortificaciones de León, Salamanca, Zamora y Valladolid (JCyL).</li>
<li><b>2012</b> Sistema Territorial Patrimonial de la Frontera de Portugal (JCyL).</li>
<li><b>2016</b> Estudio de conservación de Bienes de Interés Cultural de titularidad estatal [50 BIC], coordinador de equipo.</li></ul>
<h3>Colaborador en redacción de proyectos y seguimiento de obras</h3><ul>
<li><b>2007–2008</b> Intervenciones de restauración puntuales en la Muralla Renacentista de Ibiza.</li>
<li><b>2009</b> Rehabilitación de la Iglesia de Trigueros del Valle (Valladolid).</li>
<li><b>2008–2010</b> Estudios de implantación turística en Montealegre de Campos (Valladolid): proyectos básicos de hoteles e instalaciones turísticas en un Conjunto Histórico Artístico.</li>
<li><b>2010</b> Reparación de un cubo de la muralla de Mansilla de las Mulas (León).</li>
<li><b>2010</b> Plataforma para visitantes en el Caballero de la torre del Castillo de La Mota, Medina del Campo (Valladolid).</li>
<li><b>2013</b> Proyecto y obras de restauración de la Puerta de San Andrés de Villalpando (Zamora).</li>
<li><b>2013</b> Restauración y seguimiento arqueológico en la puerta del castillo de San Pedro de Latarce (Valladolid).</li>
<li><b>2015</b> Reparación de un tramo de la Muralla de Roa (Burgos).</li>
<li><b>2015–2016</b> Proyecto de restauración de la muralla del Postigo de Santa María, Almazán (Soria).</li></ul>
<p class="mt" style="margin-top:24px"><a href="https://fernandocobosestudio.es/estudios-y-planes/" rel="noopener">Fernando Cobos Estudio · estudios y planes →</a></p>
</section>''','restauracion.html')

page('publicaciones.html','Publicaciones','''<section class="intro"><p class="kicker">Investigación</p><h1>Publicaciones</h1></section>
<section class="libro"><img src="img/_secciones/publicacion.jpg" alt="Portada del libro Castros y recintos de la frontera de León en los siglos XII y XIII">
<div><h2>Castros y recintos de la frontera de León en los siglos XII y XIII</h2><p class="lead">Fortificaciones de tapial de cal y canto o mampostería encofrada.</p>
<dl class="ficha"><dt>Autores</dt><dd>Fernando Cobos Guerra, José Javier de Castro Fernández y Rodrigo Canal Arribas</dd><dt>Colección</dt><dd>Documentos PAHIS · Junta de Castilla y León</dd><dt>Año</dt><dd>2012</dd></dl></div></section>''','publicaciones.html')

page('servicios.html','Servicios','''<section class="intro two"><div><p class="kicker">Qué hago</p><h1>Servicios</h1></div><img src="img/_secciones/servicios.jpg" alt="Construcción rural en Tierra de Campos"></section>
<section class="tres">
<div style="--c:var(--r)"><h2>Arquitectura</h2><p>Estudios, memorias, proyectos, urbanismo, presupuestos, reparcelaciones, informes…</p><p>Viviendas, urbanizaciones, almacenes, naves, solares y fincas, comercios, negocios, oficinas…</p><p>Obra nueva, restauración, rehabilitación, intervenciones en patrimonio protegido, obra pública…</p></div>
<div style="--c:var(--y)"><h2>Investigación</h2><p>Ámbito arquitectónico: constructivo, de diseño, patrimonial, tradicional e histórico.</p><p>Investigación evolutiva urbana y rústica, territorio y núcleos de población.</p></div>
<div style="--c:var(--g)"><h2>Diseño</h2><p>Diseño de interiores en viviendas, locales comerciales, oficinas…</p><p>Diseño gráfico: logotipos, folletos promocionales e informativos, imagen de empresa, cartelería…</p><p>Diseño estructural y constructivo en obra nueva e intervenciones de rehabilitación.</p></div>
</section>''','servicios.html')

page('diseno.html','Diseño','''<section class="intro"><p class="kicker">Diseño gráfico · cartografía · imagen</p><h1>Diseño</h1>
<p class="lead">Cartelería, folletos, guías turísticas, imagen corporativa y de producto, digital y web, para turismo, empresas e instituciones públicas.</p></section>
<section><h2>Planos topográficos · San Pedro de Latarce 2015</h2><p class="mt">Dos versiones: sobre fondo blanco y sobre ortofoto.</p><p class="prox">Imágenes próximamente.</p></section>''','diseno.html')

page('arquitecto.html','Arquitecto','''<section class="intro two"><div><p class="kicker">Rodrigo Canal Arribas</p><h1>Arquitecto</h1>
<blockquote>«La arquitectura es cuestión de armonías, una pura creación del espíritu. Empleando piedra, madera, hormigón, se construyen casas, palacios; eso es construcción: el ingeniero trabajando; pero en un instante, tocas mi corazón, me haces bien, me siento feliz y digo: esto es hermoso, esto es arquitectura, el arte entra en mí.»<cite>Le Corbusier</cite></blockquote></div>
<img src="img/_secciones/rodrigo.jpg" alt="Rodrigo Canal Arribas"></section>
<section class="lista bio">
<ul>
<li><b>1980</b> Nace en Valladolid.</li>
<li><b>1998</b> Ingresa en la Escuela Técnica Superior de Arquitectura de Valladolid.</li>
<li><b>2004</b> Completa estudios en el Politecnico di Milano y, a su regreso, empieza como becario en el estudio de Fernando Cobos Guerra, con quien sigue colaborando.</li>
<li><b>2009</b> Termina la carrera y comienza a ejercer como profesional liberal, colaborando con los arquitectos Ricardo Martín, Clara Justo y Laura Fernández.</li>
</ul>
<p>Hoy dirige su estudio en San Pedro de Latarce, localidad a la que ha estado ligado toda su vida, mantiene su relación con Fernando Cobos Estudio Arquitectura y es doctorando en arquitectura por la Universidad de Valladolid.</p>
<p>Ha participado en planes directores, en proyectos de restauración de castillos, murallas e iglesias y en estudios de catalogación del patrimonio a escala regional. Es coautor del libro <a href="publicaciones.html"><i>Castros y recintos de la frontera de León en los siglos XII y XIII</i></a>, con el arquitecto Fernando Cobos y el historiador Javier de Castro.</p>
<p>Durante su colaboración con Clara Justo conoció la obra pública de pequeños municipios, con presupuestos ajustados y necesidades elementales. Como arquitecto autónomo ha construido viviendas unifamiliares en el medio rural, reformado pisos y adaptado locales en la ciudad, proyectado edificios polivalentes en zonas industriales, pequeñas construcciones y rehabilitaciones, informes y estudios, y el diseño gráfico de guías, folletos turísticos y carteles.</p>
</section>''','arquitecto.html')

page('contacto.html','Contacto','''<section class="intro"><p class="kicker">Estudio de arquitectura</p><h1>Contacto</h1></section>
<section class="contacto">
<div><h3>Estudio</h3><p>Plaza Mayor, 3<br>47851 San Pedro de Latarce (Valladolid)</p><p class="mt">Arquitecto colegiado n.º 3226 · COACYLE (Valladolid)</p></div>
<div><h3>Correo</h3><p><a href="mailto:canalwalker@gmail.com">canalwalker@gmail.com</a><br><a href="mailto:rodrigocanalarribas@gmail.com">rodrigocanalarribas@gmail.com</a></p></div>
<div><h3>Teléfono</h3><p>Móvil <a href="tel:+34630116841">630 11 68 41</a><br>Tel./fax 983 72 30 56</p></div>
</section>
<p class="mt"><a href="https://www.openstreetmap.org/search?query=Plaza%20Mayor%203%2C%20San%20Pedro%20de%20Latarce" rel="noopener">Ver en el mapa →</a></p>''','contacto.html')
print('ok', len(P), 'proyectos')
