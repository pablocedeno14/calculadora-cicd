from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import py_compile

raiz = Path(__file__).resolve().parent
for nombre in ('app.py', 'calculadora.py'):
    py_compile.compile(str(raiz / nombre), doraise=True)

dist = raiz / 'dist'
dist.mkdir(exist_ok=True)
artefacto = dist / 'calculadora.zip'
with ZipFile(artefacto, 'w', compression=ZIP_DEFLATED) as archivo:
    for nombre in ('app.py', 'calculadora.py', 'requirements.txt', 'templates/index.html'):
        archivo.write(raiz / nombre, nombre)
with ZipFile(artefacto) as archivo:
    assert archivo.testzip() is None
print('Construcción completada: dist/calculadora.zip')
