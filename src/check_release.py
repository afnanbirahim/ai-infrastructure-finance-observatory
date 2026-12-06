"""Verify the frozen public release inventory and SHA-256 manifest."""
from pathlib import Path
import hashlib
ROOT=Path(__file__).resolve().parents[1]
def main():
    manifest=ROOT/'SHA256SUMS.txt'
    paths=set()
    for line in manifest.read_text().splitlines():
        digest,name=line.split(maxsplit=1); name=name.removeprefix('./'); p=ROOT/name
        assert p.resolve().is_relative_to(ROOT.resolve()) and p.is_file(),name
        assert hashlib.sha256(p.read_bytes()).hexdigest()==digest,name
        assert p.suffix.lower() not in {'.zip','.xlsx','.xls','.xlsm','.sqlite','.db','.parquet','.gz','.docx'},name
        assert not any(part in {'raw','private','prior','work_samples'} for part in Path(name).parts),name
        paths.add(name)
    actual={p.relative_to(ROOT).as_posix() for p in ROOT.rglob('*') if p.is_file() and not set(p.relative_to(ROOT).parts)&{'.git','.venv','__pycache__','outputs'} and p!=manifest}
    assert paths==actual,(paths-actual,actual-paths)
    assert len(list((ROOT/'papers').glob('*.pdf')))==3
    assert len(list((ROOT/'figures').glob('*.png')))==7
    assert len(list((ROOT/'figures').glob('*.svg')))==7
    print(f'Release verified: {len(paths)} manifested files, no prohibited raw/archive files.')
if __name__=='__main__': main()
