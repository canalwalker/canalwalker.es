import os
D=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES=[('index.html','Inicio'),('elpueblo.html','El pueblo'),('documentos.html','Documentos'),('empresas.html','Empresas y oficios'),('lugares.html','Lugares y paisajes'),('datos.html','Datos y estadísticas'),('visita.html','Visita fugaz')]
OLD={'elpueblo.html':'2003/elpueblo.html','documentos.html':'2003/documentos.html','empresas.html':'2003/empresasyoficios.html','lugares.html':'2003/lugaresypaisajes.html','datos.html':'2003/datosyestadisticas.html','visita.html':'2003/Fotos/visitafugaz.htm'}
def head(title):
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="format-detection" content="telephone=no, address=no, email=no">
<title>{title} · San Pedro de Latarce</title>
<meta name="description" content="San Pedro de Latarce (Valladolid): el pueblo, documentos, lugares y paisajes, fotos.">
<link rel="icon" href="img/escudo-icono.png" type="image/png">
<link href="https://fonts.googleapis.com/css2?family=Jost:wght@300;400;500&family=Cormorant+Garamond:ital,wght@0,500;1,400&display=swap" rel="stylesheet">
<link rel="stylesheet" href="sp.css">
'''
def nav(cur):
    tabs='\n    '.join(f'<a href="{f if f!="index.html" else "./"}"{" aria-current=\"page\"" if f==cur else ""}>{n}</a>' for f,n in PAGES[1:])
    return f'''<header class="top"><div class="in">
  <a class="marca" href="./"><img src="img/escudo.png" alt=""><b>San Pedro de Latarce</b></a>
  <nav class="tabs" aria-label="Secciones">
    {tabs}
  </nav>
</div></header>
'''
FOOT='''<footer><div class="in">
  <a href="../"><img src="../img/logo-canalwalker.svg" alt="canalwalker"></a>
  <span class="grow">Una página de <a href="../">canalwalker.es</a> · <a href="2003/inicio.htm">ver la web original de 2003</a></span>
  <span><a href="mailto:canalwalker@gmail.com">canalwalker@gmail.com</a></span>
</div></footer>
</body>
</html>
'''
def stub(f,n):
    return head(n)+'</head>\n<body>\n'+nav(f)+f'''<main>
  <section style="border-top:0">
    <div class="kicker">San Pedro de Latarce</div>
    <h1>{n}</h1>
    <p class="prox" style="margin-top:28px">Página en preparación. Mientras tanto puedes ver <a href="{OLD[f]}">la versión de 2003</a>.</p>
  </section>
</main>
'''+FOOT
if __name__=='__main__':
    for f,n in PAGES[1:]:
        p=os.path.join(D,f)
        if not os.path.exists(p) or 'Página en preparación' in open(p).read():
            open(p,'w').write(stub(f,n))
