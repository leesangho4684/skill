"""Exercise the installed folder independently of the development environment."""
import os
from pathlib import Path
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

with TemporaryDirectory() as temp:
    root = Path(temp)
    package = root / 'installed'
    shutil.copytree(Path(__file__).resolve().parents[1]/'ui-design', package)
    output = root / '시안 비교'
    png = package / 'assets/attendance-layouts.png'
    original = png.read_bytes()
    def export():
        return subprocess.run([sys.executable, '-I', '-S', str(package/'scripts/preview.py'), str(output)],
                              cwd=root, env={**os.environ, 'PATH': ''}, capture_output=True, text=True)
    for filename in ('WA-layouts.png','WA-layouts-1.png'):
        result = export()
        assert result.returncode == 0, result.stderr
        assert Path(result.stdout.strip()) == output / filename
        assert (output / filename).read_bytes() == original
    for damaged in (original[:-16], original[:200]+bytes([original[200]^1])+original[201:]):
        png.write_bytes(damaged)
        assert export().returncode != 0
    assert len(list(output.iterdir())) == 2
    assert (output/'WA-layouts.png').read_bytes() == original
print('Isolated export, repeat, truncation and corruption checks passed')
