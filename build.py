"""Baut das installierbare ZIP aus dem Verzeichnis reflexion/.

Der Marketplace im Repository dient der CLI-Installation. Das ZIP enthält
nur die Laufzeitdateien samt Lizenz. tests/test_package.py prüft die Dateiliste,
tests/install.py prüft die installierten Bytes. Ein Build ersetzt das ZIP
der Manifestversion und schreibt SHA256SUMS für genau diese Version.
"""
import hashlib
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

ROOT = Path(__file__).resolve().parent
src = ROOT / 'reflexion'
version = json.loads((src/'plugin.json').read_text())['version']
target = ROOT / 'dist' / f'Reflexion-{version}.zip'
target.parent.mkdir(exist_ok=True)
with ZipFile(target, 'w') as archive:
    for file in sorted(src.rglob('*')):
        if file.is_symlink():
            raise ValueError(file)
        if file.is_file():
            # ZipInfo verwendet einen festen Zeitstempel statt lokaler Änderungszeiten.
            entry = ZipInfo(file.relative_to(ROOT).as_posix())
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, file.read_bytes(), compress_type=ZIP_DEFLATED)
digest = hashlib.sha256(target.read_bytes()).hexdigest()
(target.parent/'SHA256SUMS').write_text(f'{digest}  {target.name}\n')
print(digest, target)
