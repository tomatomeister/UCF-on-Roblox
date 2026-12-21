"""Consolidate a complete, already tested, numbered local Roblox place.

Run from the project root. Never open or save the numbered copies in-place
during acceptance testing. Use a scratch copy before moving the pointer.
"""
from pathlib import Path
from hashlib import sha256
from tempfile import NamedTemporaryFile
import argparse
import os
import re

def digest(path):
    return sha256(path.read_bytes()).hexdigest()

def atomic_copy(data, dest):
    with NamedTemporaryFile(dir=dest.parent, prefix='.review-', delete=False) as f:
        f.write(data)
        f.flush()
        os.fsync(f.fileno())
    Path(f.name).replace(dest)

def promote(numbered):
    root=Path('previews')
    if not re.fullmatch(r'UCF-Campus-[0-9]+\.[0-9]+(?:-[A-Z][A-Z0-9]*)?\.rbxl',numbered.name):
        raise ValueError('Choose a numbered whole-campus preview')
    if numbered.parent.resolve()!=root.resolve() or numbered.is_symlink():
        raise ValueError('Expected a local file in previews')
    data=numbered.read_bytes()
    if not data.startswith(b'<roblox!') or len(data)<9_000_000:
        raise ValueError('Incomplete or unrecognized place')
    key=sha256(data).hexdigest()
    dest=root/'UCF-Campus-Latest.rbxl'
    if dest.is_symlink() or (root/(dest.name+'.lock')).exists():
        raise RuntimeError('The rolling preview is linked or open in Studio. Leave it intact.')
    if dest.exists() and digest(dest)!=key:
        old=digest(dest)
        if not any(digest(p)==old for p in root.glob('UCF-Campus-[0-9]*.rbxl')):
            # A local save outside the build process. Keep it untouched.
            raise RuntimeError('The rolling preview has local edits. Use the new numbered file.')
    if not dest.exists() or digest(dest)!=key:
        atomic_copy(data,dest)
    if digest(dest)!=key or digest(numbered)!=key:
        raise IOError('Place changed while copying')
    manifest=(f'{key}  {numbered.name}\n{key}  {dest.name}\n').encode()
    atomic_copy(manifest,root/'Latest-SHA256SUMS.txt')
    print(f'{dest} matches {numbered.name}, {len(data):,} bytes, SHA-256 {key}')

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('numbered',type=Path)
    promote(parser.parse_args().numbered)
