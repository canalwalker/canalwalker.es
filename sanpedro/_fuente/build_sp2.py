import os,re,html,sys
sys.path.insert(0,os.path.dirname(__file__))
from build_sp import head,nav,FOOT,D
from conv import blocks,load
O=D+'/2003/'
e=html.escape
FIX=[('historía','historia'),('llegasemos','llegásemos'),('construyendola','construyéndola'),('demolicion','demolición'),('priedra','piedra'),('Vírgen','Virgen'),('escabar','excavar'),('hagazgo','hallazgo'),('volvío','volvió'),('Depues','Después'),('hornor','honor'),('esplendío','espléndido'),('tambien','también'),('Estracto,','Extracto'),('entorno al','en torno al'),('d.d.C.','d. C.'),('corroido','corroído'),('aparecerÃ¡s','aparecerás')]
def fix(s):
    for a,b in FIX: s=s.replace(a,b)
    return s
def page(f,title,body,cur=None,extra=''):
    cur=cur or f
    return head(title)+extra+'</head>\n<body>\n'+nav(cur)+'<main>\n'+body+'\n</main>\n'+FOOT.replace('</body>','<script src="sp.js" defer></script>\n</body>')
def intro(k,h,lead=''):
    return f'<section class="intro"><div class="kicker">{k}</div><h1>{h}</h1>'+(f'<p class="lead">{lead}</p>' if lead else '')+'</section>'
def fig(big,small,cap,cls='g'):
    return f'<figure><a href="{big}" class="{cls}"><img src="{small}" alt="{e(re.sub("<[^>]+>","",cap))}" loading="lazy"></a><figcaption>{cap}</figcaption></figure>'
def w(f,s): open(D+'/'+f,'w',encoding='utf-8').write(s); print('ok',f,len(s))

# ---------- El pueblo ----------
aereas=[('2003/aerea1k.jpg','2003/aerea1.jpg','Vista aérea (1)'),('2003/aerea2k.jpg','2003/aerea2.jpg','Vista aérea (2), del mismo día que la anterior'),('2003/aerea3k.jpg','2003/aerea3.jpg','Vista aérea (3), algo posterior'),('2003/vistaaerea1.JPG','2003/vistaaerea_picture.JPG','Hacia 1950: el río aún sin encauzar y el puente romano en pie')]
planos=[('2003/plano_b.jpg','2003/plano_bpicture.jpg','<b>Plano general.</b> Vías asfaltadas en gris, carreteras de acceso, río y lugares de interés.'),
 ('2003/plano_muralla.gif','2003/plano_murallapictura.gif','<b>La muralla desaparecida.</b> Posible trazado del recinto amurallado.'),
 ('2003/parcelario_2.JPG','2003/parcelario_picture_3.JPG','<b>Parcelario.</b> De precisión relativa; muestra el fraccionamiento del casco urbano.')]
body=intro('San Pedro de Latarce','El pueblo','La villa vista desde el aire y sobre el plano: cómo era, cómo ha cambiado y por dónde iba su muralla.')
body+='<section><h2>Fotos aéreas</h2><p class="lead">Fotografías cedidas por el bar Fili. Las dos primeras se hicieron el mismo día, bastante antes que la tercera; comparándolas se ven cambios muy fuertes, y aún mayores si se piensa en el pueblo de hoy. No conocemos la fecha exacta: si sabes cuándo se tomaron, cuéntanoslo. La última es de hacia 1950, cuando todavía no se había derribado el puente romano.</p><div class="gal2">'+''.join(fig(*a) for a in aereas)+'</div></section>'
body+='<section><h2>Planos</h2><div class="gal2">'+''.join(fig(*p) for p in planos)+'</div><p class="mt">Más planos del término (pueblos limítrofes, cultivos y geología) en <a href="datos.html">Datos y estadísticas</a>.</p></section>'
w('elpueblo.html',page('elpueblo.html','El pueblo',body))

# ---------- Documentos ----------
body=intro('San Pedro de Latarce','Documentos','Textos antiguos sobre la villa, transcritos para poder leerlos y buscarlos con comodidad.')
body+='''<section class="docs">
<a class="doc" href="geografia-historia-1928.html"><img src="2003/calle_cesar_silio_picture.jpg" alt=""><div><span class="kicker">1928</span><h2>Geografía e historia de San Pedro de Latarce</h2><p>José María Ríos y Martín, profesor normal. Oviedo, Tipografía Ojanguren. Situación, clima, agricultura, monumentos, cofradías e historia de la villa, dedicada «a los niños y niñas».</p></div></a>
<a class="doc" href="ordenanzas-1908.html"><img src="img/escudo.png" alt="" style="object-fit:contain;background:#fff;padding:14px"><div><span class="kicker">1908</span><h2>Ordenanzas municipales</h2><p>Copia literal de las ordenanzas de la villa: distritos, procesiones, espectáculos, cencerradas, hornos, policía rural… Extraído de <i>El gobierno de los ayuntamientos de la provincia de Valladolid</i>, de Carlos Merchán Fernández.</p></div></a>
</section>'''
w('documentos.html',page('documentos.html','Documentos',body))

def doc_html(bl,heads2=(),skip_tail=2):
    out=[];buf=[]
    def flush():
        if buf: out.append('<p class="verso">'+'<br>'.join(buf)+'</p>'); buf.clear()
    for x in bl[:len(bl)-skip_tail]:
        plain=re.sub('<[^>]+>','',x).strip()
        if plain in heads2: flush(); out.append(f'<h2>{e(plain.capitalize())}</h2>'); continue
        if not buf and not plain.endswith('..') and len(plain)<48 and plain.endswith('.') and (',' not in plain or len(plain)<40) and plain[0].isupper() and '....' not in plain:
            flush(); out.append(f'<h3>{e(plain[:-1])}</h3>'); continue
        if len(plain)<72 and not plain.endswith('.') or '....' in plain or plain.endswith('"'):
            buf.append(x); continue
        flush(); out.append(f'<p>{x}</p>')
    flush(); return '\n'.join(out)

g=blocks(O+'geo_his.htm')
cover='''<section class="intro"><div class="kicker">Documentos · 1928</div><h1>Geografía e historia de San Pedro de Latarce</h1>
<p class="lead">Por don José M. Ríos y Martín, profesor normal. Oviedo: Tipografía Ojanguren, 1928.</p></section>
<figure class="doc-fig"><a href="2003/calle_cesar_silio.jpg" class="g"><img src="2003/calle_cesar_silio.jpg" alt="Calle César Silió"></a><figcaption>Calle César Silió.</figcaption></figure>'''
txt='<h2>A los niños y niñas</h2>\n'+'\n'.join(f'<p>{x}</p>' for x in g[12:16])+f'\n<p class="firma">{g[16]}</p>\n<h2>San Pedro de Latarce en 1928</h2>\n'+doc_html(g[19:],heads2=('HISTORIA','EPÍLOGO'))
txt=txt.replace('<h2>Historia</h2>','<h2>Historia</h2>\n<figure class="doc-fig"><a href="2003/puente_romano.JPG" class="g"><img src="2003/puente_romano.JPG" alt="Puente romano"></a><figcaption>El puente romano, hoy desaparecido.</figcaption></figure>',1)
w('geografia-historia-1928.html',page('geografia-historia-1928.html','Geografía e historia (1928)',cover+'<article class="texto">'+txt+'</article><p class="volver"><a href="documentos.html">← Documentos</a></p>',cur='documentos.html'))

o=blocks(O+'ordenanzas.html')
out=[];i=11
while i<len(o)-2:
    x=re.sub('<[^>]+>','',o[i]).strip()
    if x.startswith('Capítulo'):
        t=re.sub('<[^>]+>','',o[i+1]).strip()
        if t.startswith('Art.'): out.append(f'<h3>{e(x.split()[0])} {e(x.split()[1].lower())}</h3>'); i+=1; continue
        out.append(f'<h3>{e(x.split()[0])} {e(x.split()[1].lower())}<small>{e(t.capitalize())}</small></h3>'); i+=2; continue
    if x in ('HORNOS','DISPOSICIÓN ADICIONAL'): out.append(f'<h3>{e(x.capitalize())}</h3>'); i+=1; continue
    if i>=189: out.append(f'<p class="firma">{o[i]}</p>'); i+=1; continue
    out.append(f'<p>{o[i]}</p>'); i+=1
cover='''<section class="intro"><div class="kicker">Documentos · 1908</div><h1>Ordenanzas municipales de San Pedro de Latarce</h1>
<p class="lead">Ayuntamiento de San Pedro de Latarce, provincia de Valladolid. Copia literal de las ordenanzas municipales de esta villa. Extraído de <i>El gobierno de los ayuntamientos de la provincia de Valladolid (época constitucional)</i>, de Carlos Merchán Fernández.</p></section>'''
w('ordenanzas-1908.html',page('ordenanzas-1908.html','Ordenanzas municipales (1908)',cover+'<article class="texto">'+'\n'.join(out)+'</article><p class="volver"><a href="documentos.html">← Documentos</a></p>',cur='documentos.html'))

# ---------- Empresas y oficios ----------
body=intro('San Pedro de Latarce','Empresas y oficios','Quién es quién en San Pedro: comercios, bares, talleres, agricultores, ganaderos, oficios y servicios del pueblo.')
body+='''<section><div class="aviso"><h2>¿Tienes un negocio o un oficio en San Pedro?</h2>
<p>Esta página se irá llenando con lo que nos mandéis. Solo tienes que decirlo y aparecerás aquí: nombre, a qué te dedicas, dirección, teléfono o web, y una foto si quieres.</p>
<a class="btn" href="mailto:canalwalker@gmail.com?subject=Empresas%20y%20oficios%20%C2%B7%20San%20Pedro%20de%20Latarce">Quiero aparecer</a></div>
<figure class="doc-fig" style="margin-top:36px"><img src="2003/carro2.jpg" alt="Carro antiguo"><figcaption>Los oficios de siempre también tienen sitio aquí.</figcaption></figure></section>'''
w('empresas.html',page('empresas.html','Empresas y oficios',body))

# ---------- Lugares y paisajes ----------
er=[fix(x) for x in blocks(O+'laermita.html')]
ermita='\n'.join(f'<p>{x}</p>' for x in er[2:5])+f'\n<h3>{re.sub("<[^>]+>","",er[5])}</h3>\n<p>{er[6]}</p>\n<p>{er[7]}</p>\n<h3>Del texto de José María Ríos (1928)</h3>\n'+'\n'.join(f'<p>{x}</p>' for x in er[9:12])+'\n<p class="verso">'+'<br>'.join(er[12:30])+'</p>\n<p class="firma">Fernán Duero</p>\n'+'\n'.join(f'<p>{x}</p>' for x in er[32:34])
body=intro('San Pedro de Latarce','Lugares y paisajes','Rincones del término: los meandros del Sequillo en las Vilias y la ermita de Santa María de la Bóveda.')
body+=f'''<section id="vilias"><h2>Las Vilias</h2><div class="gal2">{fig('2003/villias.jpg','2003/villias.jpg','Se acaba el verano, pero las abundantes lluvias de 2002 han teñido todo de distintos tonos de verde.')}{fig('2003/villias2.jpg','2003/villias2.jpg','Los meandros del río Sequillo desde el lugar conocido como el barranco de Hollywood.')}</div></section>
<section id="ermita"><h2>La ermita de Santa María de la Bóveda</h2>
<div class="gal2 c4">{fig('2003/ermita_desde_Villar.jpg','2003/ermita_desde_Villar.jpg','Desde el camino de Villar')}{fig('2003/ermita.jpg','2003/ermita.jpg','Vista frontal, con la Cruz que permaneció en el lugar mientras no hubo construcción')}{fig('2003/virg.JPG','2003/virg.JPG','La Virgen de la Bóveda')}{fig('2003/ermita_desde_San_Pedro.jpg','2003/ermita_desde_San_Pedro.jpg','Desde San Pedro')}</div>
<article class="texto">{ermita}</article></section>'''
w('lugares.html',page('lugares.html','Lugares y paisajes',body))

# ---------- Datos ----------
terr=[('2003/puebloslimitrofes.jpg','2003/puebloslimitrofespicture.JPG','<b>Pueblos limítrofes</b>, con el contorno de sus términos municipales.'),
 ('2003/san_cultivos_1978.JPG','2003/san_cultivos_1978picture_2.JPG','<b>Cultivos (1978).</b> Uso del suelo por colores; los caminos no son los actuales.'),
 ('2003/san_geologico.JPG','2003/san_geologico_picture_2.JPG','<b>Mapa geológico</b> de San Pedro y su entorno.')]
body=intro('San Pedro de Latarce','Datos y estadísticas','El término municipal en mapas y algunos datos de la villa.')
body+='<section><h2>El término</h2><div class="gal2">'+''.join(fig(*t) for t in terr)+'</div></section>'
body+='''<section><h2>San Pedro en 1928</h2><div class="datos">
<div><b>Provincia</b><span>Valladolid</span></div><div><b>Partido judicial (1928)</b><span>Mota del Marqués</span></div>
<div><b>Superficie cultivable</b><span>unas 4.400 ha</span></div><div><b>Población (censo de 1920)</b><span>1.793 habitantes</span></div>
<div><b>Río</b><span>Sequillo</span></div><div><b>Escuelas (1928)</b><span>4 nacionales</span></div></div>
<p class="mt">Datos tomados de <a href="geografia-historia-1928.html">Geografía e historia de San Pedro de Latarce</a> (1928).</p></section>
<section><div class="aviso"><h2>Datos de hoy</h2><p>Para población, superficie y otros datos actuales, consulta el Instituto Nacional de Estadística y la Junta de Castilla y León. Si tienes datos, fotos o curiosidades del pueblo que quieras compartir, escríbenos.</p>
<p><a class="btn" href="https://www.ine.es/nomen2/index.do" rel="noopener">INE · Nomenclátor</a> <a class="btn" href="mailto:canalwalker@gmail.com?subject=Datos%20%C2%B7%20San%20Pedro%20de%20Latarce">Enviar datos</a></p></div></section>'''
w('datos.html',page('datos.html','Datos y estadísticas',body))

# ---------- Visita fugaz ----------
s=load(O+'Fotos/visitafugaz.htm')
body_=re.search(r'(?is)<body.*?>(.*)</body>',s).group(1)
parts=re.split(r'(?i)(<img[^>]+>)',body_)
items=[];caps=[]
for k in range(1,len(parts),2):
    tn=re.search(r'(?i)src="([^"]+)"',parts[k]).group(1)
    if not tn.startswith('TN_'): continue
    big=tn[3:]
    import os as _o
    cand=[f for f in _o.listdir(O+'Fotos') if f.lower()==big.lower()]
    big=cand[0] if cand else tn
    seg=parts[k+1] if k+1<len(parts) else ''
    c=html.unescape(re.sub(r'\s+',' ',re.sub('<[^>]+>',' ',seg))).strip()
    items.append((big,tn)); caps.append(c)
CAPFIX={'e lrío':'el río','hacía 1985':'hacia 1985','atardece_junto_al_rio':'atardece junto al río','rio':'río','St,MÂª':'Sta. M.ª','St,Mª':'Sta. M.ª'}
out=[]
for (big,tn),c in zip(items,caps):
    c=c.replace('inicio','').strip(' .')
    for a,b in CAPFIX.items(): c=re.sub(r'\b'+re.escape(a)+r'\b',b,c) if a.isalpha() else c.replace(a,b)
    c=c.replace(' ,',',').replace('san pedro','San Pedro').replace('M-30','M‑30')
    c=c[:1].upper()+c[1:]
    out.append(fig('2003/Fotos/'+big,'2003/Fotos/'+tn,e(c)))
body=intro('San Pedro de Latarce','Visita fugaz','Un paseo en fotos por el pueblo: calles, plazas, el castillo, el río, la iglesia y hasta las nevadas. Pulsa en cualquier foto para verla en grande.')
body+='<section><div class="gal3">'+''.join(out)+'</div></section>'
w('visita.html',page('visita.html','Visita fugaz',body))
print(len(items),'fotos visita'); print(caps[:6])
