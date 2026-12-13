"""Insertar enlaces publicados en el informe sin modificar la plantilla."""
from pathlib import Path
import sys
import fitz

if len(sys.argv)!=3:
    sys.exit('Uso: python enlazar.py URL_CARPETA_GITHUB URL_VIDEO')
base,video = sys.argv[1].rstrip('/'),sys.argv[2]
if '/tree/' not in base or not all(url.startswith('https://') for url in (base,video)):
    sys.exit('Usa la URL HTTPS de la carpeta de GitHub y la URL HTTPS del video.')
raiz = Path(__file__).resolve().parent
pdf = fitz.open(raiz/'Informe_MIO.pdf')
p = pdf[1]
campos = [('[Insertar enlace directo]', 'Abrir carpeta', base),
          ('[Insertar enlace de reproducción]', 'Reproducir video', video)]
destinos = []
for texto, titulo, url in campos:
    caja, = p.search_for(texto)
    destinos.append((caja,titulo,url))
    p.add_redact_annot(caja,fill=(1,1,1))
p.apply_redactions()
for caja,titulo,url in destinos:
    p.insert_text((caja.x0,caja.y1-3),titulo,fontname='tiro',fontsize=12,color=(0,.3,.5))
    p.insert_link({'kind':fitz.LINK_URI,'from':caja,'uri':url})
for ruta in ['datos/','agrupar.py','docs/Datos.pdf','docs/Pruebas.pdf','docs/Guion.pdf']:
    caja = p.search_for(ruta)[0]
    destino = base if ruta.endswith('/') else base.replace('/tree/','/blob/',1)
    p.insert_link({'kind':fitz.LINK_URI,'from':caja,'uri':destino+'/'+ruta.rstrip('/')})
pdf.save(raiz/'Entrega_final.pdf',garbage=4,deflate=True)
