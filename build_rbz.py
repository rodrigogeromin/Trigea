from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
root = Path(__file__).resolve().parent
out = root / "dist" / "trigea-0.0.1.rbz"
out.parent.mkdir(exist_ok=True)
with ZipFile(out,"w",ZIP_DEFLATED) as archive:
    for path in sorted((root/"extension").rglob("*.rb")):
        archive.write(path,path.relative_to(root/"extension"))
print(out)
