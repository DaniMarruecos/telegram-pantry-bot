"""Mete la demo entera en un solo HTML que funciona sin servidor (para el enlace privado de claude.ai).

Uso:  python3 scripts/inline.py dist/client salida.html

Qué hace:
- Junta las páginas de la demo en un solo documento. Cada página va en un <template> y un enrutador pequeño
  la pinta según el hash (#/encimeras/, #/presupuesto/?producto=corte). Los enlaces internos se reescriben.
- Estilos y favicon, en línea. Imágenes de astro:assets, en data: (una sola vez cada una, se ponen al pintar).
- Scripts de cada página: se empaquetan con esbuild (de node_modules) en IIFE, sin imports.
- Sin servidor, los formularios abren WhatsApp o el email con el texto listo (src/scripts/formularios.ts).
"""
import base64
import json
import mimetypes
import os
import re
import subprocess
import sys
import tempfile

dist, salida = sys.argv[1], sys.argv[2]
raiz = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
esbuild = os.path.join(raiz, 'node_modules', '.bin', 'esbuild')

PAGINAS = ['/', '/encimeras/', '/corte-de-tableros/', '/cubrerradiadores/', '/presupuesto/', '/contacto/', '/pendiente/']

ATTR = r'(?:"([^"]*)"|\'([^\']*)\'|([^\s>]+))'  # valor de atributo con o sin comillas


def leer(ruta, modo='r'):
    with open(os.path.join(dist, ruta.lstrip('/')), modo, **({} if 'b' in modo else {'encoding': 'utf-8'})) as f:
        return f.read()


def valor(m, i=1):
    return next(g for g in m.groups()[i - 1:i + 2] if g is not None)


def data_uri(ruta):
    tipo = mimetypes.guess_type(ruta)[0] or 'application/octet-stream'
    return f'data:{tipo};base64,' + base64.b64encode(leer(ruta, 'rb')).decode()


def empaquetar(codigo):
    """IIFE autocontenido a partir de un módulo (con sus imports resueltos desde dist/_astro)."""
    with tempfile.NamedTemporaryFile('w', suffix='.mjs', dir=os.path.join(dist, '_astro'), delete=False, encoding='utf-8') as f:
        f.write(codigo)
        tmp = f.name
    try:
        r = subprocess.run([esbuild, tmp, '--bundle', '--format=iife', '--minify', '--target=es2020', '--log-level=error'],
                           capture_output=True, text=True, check=True)
        return r.stdout
    finally:
        os.unlink(tmp)


css = {}
imagenes = {}
codigos = []  # código JS único
paginas = {}


def id_codigo(c):
    if c not in codigos:
        codigos.append(c)
    return codigos.index(c)


def enlace_interno(m):
    href = valor(m)
    if href.startswith('/_astro/') or href == '/favicon.svg':
        return m.group(0)
    if href.endswith('.xlsx'):
        return f'href="{data_uri(href)}"'
    ruta = href.split('#')[0].split('?')[0]
    if ruta in PAGINAS:
        return f'href="#{href}"'
    return m.group(0)


cabeza_comun = ''
for ruta in PAGINAS:
    h = leer(ruta + 'index.html')
    cabeza, cuerpo = h.split('<body', 1)
    atributos_body, cuerpo = cuerpo.split('>', 1)
    cuerpo = cuerpo.rsplit('</body>', 1)[0]
    titulo = re.search(r'<title>(.*?)</title>', cabeza, re.S).group(1)
    for m in re.finditer(r'<link[^>]*rel=(?:"?stylesheet"?)[^>]*>', cabeza):
        href = re.search(r'href=' + ATTR, m.group(0))
        if href:
            css[valor(href)] = leer(valor(href))
    if not cabeza_comun:
        cabeza_comun = ''.join(re.findall(r'<script>(?:(?!</script>).)*ver-pendiente(?:(?!</script>).)*</script>', cabeza, re.S))
    scripts = []
    # Scripts de la cabeza (módulos de Astro) y del cuerpo, en orden: primero los clásicos del cuerpo.
    clasicos, modulos = [], []
    for m in re.finditer(r'<script([^>]*)>(.*?)</script>', cabeza + cuerpo, re.S):
        attrs, codigo = m.group(1), m.group(2)
        if 'ld+json' in attrs or (len(codigo) < 300 and 'classList.add("ver-pendiente")' in codigo):
            continue
        src = re.search(r'src=' + ATTR, attrs)
        if 'module' in attrs:
            modulos.append(empaquetar(f'import "{os.path.join(os.path.abspath(dist), valor(src).lstrip("/"))}";' if src else codigo))
        else:
            clasicos.append(leer(valor(src)) if src else codigo)
    scripts = [id_codigo(c) for c in clasicos + modulos]
    cuerpo = re.sub(r'<script[^>]*>.*?</script>', '', cuerpo, flags=re.S)

    # Imágenes: src a data-inl, srcset fuera (se usa la mayor de cada imagen).
    def imagen(m):
        etiqueta = m.group(0)
        srcset = re.search(r'srcset=' + ATTR, etiqueta)
        src = re.search(r'\ssrc=' + ATTR, etiqueta)
        url = valor(srcset).split(',')[-1].strip().split(' ')[0] if srcset else valor(src)
        if url.startswith('/'):
            imagenes.setdefault(url, data_uri(url))
            etiqueta = re.sub(r'\s(?:srcset|src)=' + ATTR, '', etiqueta)
            etiqueta = etiqueta.replace('<img', f'<img data-inl="{url}"', 1)
        return etiqueta
    cuerpo = re.sub(r'<img\b[^>]*>', imagen, cuerpo)
    cuerpo = re.sub(r'href=' + ATTR, enlace_interno, cuerpo)
    paginas[ruta] = {'titulo': titulo, 'body': atributos_body.strip(), 'html': cuerpo, 'js': scripts}

favicon = data_uri('/favicon.svg')
esc = lambda s: s.replace('</script', '<\\/script')

partes = [
    '<!doctype html><html lang="es"><head><meta charset="utf-8">',
    '<meta name="viewport" content="width=device-width, initial-scale=1">',
    '<meta name="robots" content="noindex">',
    f'<title>{paginas["/"]["titulo"]}</title>',
    f'<link rel="icon" href="{favicon}">',
    cabeza_comun,
    ''.join(f'<style>{c}</style>' for c in css.values()),
    '</head><body>',
]
for ruta, p in paginas.items():
    partes.append(f'<template data-pagina="{ruta}" data-titulo="{p["titulo"]}" data-body="{p["body"].replace(chr(34), "&quot;")}" data-js="{",".join(map(str, p["js"]))}">{esc(p["html"])}</template>')
for i, c in enumerate(codigos):
    partes.append(f'<script type="text/x-mega" id="mega-js-{i}">{esc(c)}</script>')
partes.append('<script>window.__IMG=' + json.dumps(imagenes) + '</script>')
partes.append('''<script>
(function () {
  var actual = null
  function partir() {
    var h = decodeURIComponent(location.hash.slice(1))
    if (h.charAt(0) !== '/') return null
    var ancla = h.indexOf('#') >= 0 ? h.slice(h.indexOf('#') + 1) : ''
    var resto = h.split('#')[0]
    var ruta = resto.split('?')[0]
    var consulta = resto.indexOf('?') >= 0 ? resto.slice(resto.indexOf('?')) : ''
    return { ruta: ruta, consulta: consulta, ancla: ancla }
  }
  function ir(destino) {
    var d = destino || partir() || { ruta: '/', consulta: '', ancla: '' }
    var t = document.querySelector('template[data-pagina="' + d.ruta + '"]') || document.querySelector('template[data-pagina="/"]')
    var clave = t.dataset.pagina + d.consulta
    if (clave !== actual) {
      actual = clave
      window.__megaQuery = d.consulta
      var cuerpo = document.body
      ;[].slice.call(cuerpo.children).forEach(function (n) { if (n.tagName !== 'TEMPLATE' && n.tagName !== 'SCRIPT') n.remove() })
      var frag = t.content.cloneNode(true)
      frag.querySelectorAll('img[data-inl]').forEach(function (img) { img.src = window.__IMG[img.dataset.inl] })
      cuerpo.insertBefore(frag, cuerpo.firstChild)
      var clase = (t.dataset.body.match(/class=["']?([^"' ]+)/) || [])[1] || ''
      cuerpo.className = clase
      document.title = t.dataset.titulo
      t.dataset.js.split(',').filter(Boolean).forEach(function (i) {
        var s = document.createElement('script')
        s.textContent = document.getElementById('mega-js-' + i).textContent
        document.body.appendChild(s)
        s.remove()
      })
    }
    var el = d.ancla && document.getElementById(d.ancla)
    if (el) el.scrollIntoView()
    else window.scrollTo(0, 0)
    var main = document.getElementById('contenido')
    if (main && !el) main.focus({ preventScroll: true })
  }
  document.addEventListener('click', function (e) {
    var a = e.target.closest && e.target.closest('a[href^="#"]')
    if (!a || e.defaultPrevented) return
    var href = a.getAttribute('href')
    if (href.charAt(1) === '/') return
    var el = document.getElementById(href.slice(1))
    if (el) { e.preventDefault(); el.scrollIntoView(); if (el.tabIndex < 0 && !el.hasAttribute('tabindex')) el.setAttribute('tabindex', '-1'); el.focus({ preventScroll: true }) }
  })
  window.addEventListener('hashchange', function () { if (partir()) ir() })
  ir()
})()
</script></body></html>''')

html = '\n'.join(partes)
with open(salida, 'w', encoding='utf-8') as f:
    f.write(html)
sin_resolver = sorted(set(x for x in re.findall(r'(?:src|href)=["\']?(/[^"\'\s>]+)', html) if not x.startswith('//')))
print(f'{len(html) // 1024} KB · {len(paginas)} páginas · {len(imagenes)} imágenes · referencias locales sin resolver: {sin_resolver}')
