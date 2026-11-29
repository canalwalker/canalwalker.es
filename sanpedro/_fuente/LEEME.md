# San Pedro 2026 · cómo se genera

- `build_sp2.py` genera El pueblo, Documentos (+ textos de 1928 y 1908), Empresas y oficios, Lugares y paisajes, Datos y estadísticas y Visita fugaz, tomando textos e imágenes de la web original en `sanpedro/2003/`.
- `build_sp.py` tiene la cabecera, pestañas y pie comunes; `conv.py` convierte las páginas antiguas en párrafos.
- La portada (`sanpedro/index.html`) se edita a mano.
- Regenerar: `python3 sanpedro/_fuente/build_sp2.py`
