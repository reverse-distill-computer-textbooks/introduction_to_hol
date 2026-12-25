"""Run executable models against exact, bounded expectations."""
from pathlib import Path
import subprocess
import sys
import tempfile

here = Path(__file__).resolve().parent
want = "approval count example=2; split fixtures=98305\n"
with tempfile.TemporaryDirectory() as tmp:
    exe = str(Path(tmp) / "archive_count")
    subprocess.run(["rustc", "--edition=2021", "-D", "warnings",
                    str(here / "archive_count.rs"), "-o", exe], check=True)
    py = subprocess.check_output([sys.executable, str(here / "archive_count.py")], text=True)
    rs = subprocess.check_output([exe], text=True)
assert py == rs == want
print(want, end="")
