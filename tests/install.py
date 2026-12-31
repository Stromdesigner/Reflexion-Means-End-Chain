"""Installiert den ZIP-Inhalt in einem leeren, temporären Codex-Profil."""
import json
import os
from pathlib import Path
import shutil
import subprocess
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parents[1]
version = json.loads((ROOT/'reflexion/plugin.json').read_text())['version']
with TemporaryDirectory() as tmp:
    market = Path(tmp)/'market'
    profile = Path(tmp)/'profile'
    profile.mkdir()
    # Das ZIP liefert das Plugin. Der lokale Marketplace ergänzt nur den Katalogeintrag.
    shutil.copytree(ROOT/'.agents/plugins', market/'.agents/plugins')
    with ZipFile(ROOT/f'dist/Reflexion-{version}.zip') as z:
        z.extractall(market)
    for args in (['marketplace','add',str(market)], ['add','reflexion@reflexion-plugins'], ['list']):
        result = subprocess.run(['codex','plugin',*args], cwd=market,
                                env=dict(os.environ,CODEX_HOME=str(profile)), check=True,
                                capture_output=True, text=True, timeout=60)
        print(result.stdout)
    if not any('reflexion@reflexion-plugins' in line and 'installed, enabled' in line
               for line in result.stdout.splitlines()):
        raise RuntimeError('Codex meldet keine aktive Installation')
    installed = profile/'plugins/cache/reflexion-plugins/reflexion'/version

    def contents(p):
        """Vergleicht relative Pfade und Inhalte unabhängig vom temporären Profilpfad."""
        return {f.relative_to(p): f.read_bytes() for f in p.rglob('*') if f.is_file()}
    if not installed.is_dir() or contents(installed) != contents(ROOT/'reflexion'):
        raise RuntimeError('Unterschiede zwischen Installation und Quelle')
    print('Alle installierten Dateien sind bytegleich.')
