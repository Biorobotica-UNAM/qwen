"""Empaqueta los tres HTML finales y sus recursos locales, sin consultar modelos."""
from pathlib import Path
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit
import hashlib
import zipfile

ROOT = Path(__file__).resolve().parents[1]
ENTRY = ['reports/concentrado_final/index.html',
         'reports/analisis_final_20261109/Resultados_experimento_final.html',
         'reports/reporte_tesis_20261112/Reporte_tesis.html']
OUTPUT = ROOT / 'reports/descargas/resultados_finales_html.zip'


class Links(HTMLParser):
    def __init__(self):
        super().__init__()
        self.urls = []

    def handle_starttag(self, tag, attrs):
        self.urls.extend(value for key, value in attrs
                         if key in {'href', 'src'} and value)


def main():
    paths = {ROOT / rel for rel in ENTRY}
    pending = list(paths)
    while pending:
        page = pending.pop()
        parser = Links()
        parser.feed(page.read_text(encoding='utf-8'))
        for url in parser.urls:
            parts = urlsplit(url)
            if parts.scheme or parts.netloc or not parts.path:
                continue
            target = (page.parent / unquote(parts.path)).resolve()
            if not target.is_relative_to(ROOT):
                raise ValueError(f'Ruta externa al repositorio: {url}')
            if not target.is_file():
                raise FileNotFoundError(f'{page.relative_to(ROOT)}: {url}')
            if target not in paths:
                paths.add(target)
                if target.suffix == '.html':
                    pending.append(target)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    instructions = ('Resultados finales GPSR\n\nDescomprimir el ZIP completo y abrir '
                    'reports/concentrado_final/index.html en un navegador.\n'
                    'Incluye los tres HTML y sus recursos enlazados.\n'
                    'La metodologia y referencias documentales adicionales estan en el repositorio.\n'
                    'Para reproducir el analisis completo, consultar reproducibilidad/README.md '
                    'en el repositorio o el paquete de entrega reproducible.\n')
    # Fechas y permisos fijos para que la descarga sea reproducible byte a byte.
    with zipfile.ZipFile(OUTPUT, 'w', compression=zipfile.ZIP_DEFLATED, compresslevel=9) as archive:
        entries = {'LEEME.txt': instructions.encode()}
        entries.update({p.relative_to(ROOT).as_posix(): p.read_bytes() for p in sorted(paths)})
        for name, data in sorted(entries.items()):
            info = zipfile.ZipInfo(name, date_time=(2026, 11, 29, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o100644 << 16
            archive.writestr(info, data, compresslevel=9)
    checksum = hashlib.sha256(OUTPUT.read_bytes()).hexdigest()
    OUTPUT.with_suffix('.zip.sha256').write_text(f'{checksum}  {OUTPUT.name}\n')
    print(f'{OUTPUT.relative_to(ROOT)}: {len(paths)} archivos, {OUTPUT.stat().st_size} bytes, SHA-256 {checksum}')


if __name__ == '__main__':
    main()
