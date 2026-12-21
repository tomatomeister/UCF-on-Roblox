"""Build and validate offline in an isolated candidate directory on Linux."""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import mkdtemp

ROOT = Path(__file__).resolve().parent
PYTHON = Path(sys.executable).absolute()
ROJO = ROOT / '.venv-linux/bin/rojo'
EXPORTS = ('generated.csv', 'inventory.csv', 'walk.csv', 'parking.csv',
           'destinations.csv', 'flags.txt', 'evidence.csv', 'refinements.csv')


def run(folder, *args):
    print('+', ' '.join(map(str, args)), flush=True)
    subprocess.run(args, cwd=folder, check=True)


def snapshot():
    (ROOT / 'tmp').mkdir(exist_ok=True)
    folder = Path(mkdtemp(prefix='candidate-', dir=ROOT / 'tmp'))
    for pattern in ('*.py', '*.md', '*.json', '*.csv', '*.txt', '*.sh'):
        for source in ROOT.glob(pattern):
            if source.name != 'ROBLOX-STUDIO-COMPATIBILITY.md':
                shutil.copy2(source, folder / source.name)
    for name in ('world', 'src', 'tests'):
        shutil.copytree(ROOT / name, folder / name)
    references = folder / 'references'
    references.mkdir()
    for pattern in ('*.json', '*.py', 'baseline13.txt'):
        for source in (ROOT / 'references').glob(pattern):
            shutil.copy2(source, references / source.name)
    cache = folder / 'cache'
    cache.mkdir()
    for name in ('features.json', 'map.html', 'elevation.tif', 'gis.json'):
        (cache / name).symlink_to(ROOT / 'cache' / name)
    for name in ('ground.npy', 'rows06.json'):
        shutil.copy2(ROOT / 'cache' / name, cache / name)
    archive = ROOT / 'UCF Source 1.14.zip'
    if archive.is_file():
        (folder / archive.name).symlink_to(archive)
    release = folder / 'release/1.31'
    release.mkdir(parents=True)
    for source in (ROOT / 'release/1.31').glob('*.md'):
        shutil.copy2(source, release / source.name)
    shutil.copytree(ROOT / 'release/1.31/Views', release / 'Views')
    print('Candidate directory:', folder, flush=True)
    return folder


def validate(folder):
    for script in ('audit_scene.py', 'audit_walk.py', 'audit_parking.py',
                   'audit_library.py', 'audit_foliage.py', 'audit_kitchens.py', 'check_rooms.py',
                   'tests/parking_angles.py'):
        run(folder, PYTHON, script)
    # Geographic discrepancies are historically accepted but must remain visible.
    result = subprocess.run([PYTHON, 'validate.py'], cwd=folder, capture_output=True, text=True)
    print(result.stdout, end='')
    print(result.stderr, end='')
    if result.returncode not in (0, 1) or (result.returncode == 1 and 'HOLD' not in result.stderr):
        raise RuntimeError('Geographic validation failed unexpectedly')
    reviewed = (folder / 'flags.txt').read_text().splitlines()
    original = (ROOT / 'flags.txt').read_text().splitlines()
    if set(reviewed) != set(original):
        raise RuntimeError('Geographic flags changed; review candidate flags.txt against the checkpoint')


def package(folder):
    release = folder / 'release/1.31'
    for filename in EXPORTS:
        shutil.copy2(folder / filename, release / filename)
    note = ('# Linux candidate — offline validation only\n\n'
            'This candidate was generated or assembled on Linux. Studio Edit and Play '
            'checks remain pending. Included Studio screenshots and the historical '
            'testing notes are from earlier Mac builds.\n\n')
    testing = release / 'Testing.md'
    testing.write_text(note + testing.read_text())
    for script in ('parking_review.py', 'campus_guide.py', 'comparison.py', 'coverage.py'):
        run(folder, PYTHON, script)
    for name in ('Explore.html', 'Compare.html'):
        page = release / name
        html = page.read_text()
        page.write_text(html.replace('<header>', '<header><p><strong>Historical Studio captures. Linux candidate playtesting pending.</strong></p>', 1))
    run(folder, 'node', 'tests/coverage.js')
    run(folder, ROJO, 'build', '-o', release / 'UCF-Explorer-1.31.rbxl')
    run(folder, PYTHON, 'package.py')
    run(folder, 'sha256sum', '-c', 'SHA256SUMS-1.31')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('build', 'validate', 'package'))
    generation = parser.add_mutually_exclusive_group()
    generation.add_argument('--full', action='store_true', help='Regenerate all geometry and routes in the candidate')
    generation.add_argument('--building', action='append', default=[], metavar='AREA_ID', help='Regenerate selected non-garage models in the candidate')
    args = parser.parse_args()
    if args.command == 'build' and not args.full and not args.building:
        (ROOT / 'tmp').mkdir(exist_ok=True)
        folder = Path(mkdtemp(prefix='build-', dir=ROOT / 'tmp'))
        run(ROOT, ROJO, 'build', '-o', folder / 'UCF-Explorer-1.31.rbxl')
        return
    folder = snapshot()
    if args.full:
        run(folder, PYTHON, 'build.py')
        run(folder, PYTHON, 'tour.py')
    elif args.building:
        run(folder, PYTHON, 'build.py', *(arg for ident in args.building for arg in ('--building', ident)))
    if args.command == 'build':
        run(folder, ROJO, 'build', '-o', folder / 'UCF-Explorer-1.31.rbxl')
    else:
        validate(folder)
        if args.command == 'package':
            package(folder)
    print('Candidate output:', folder)


if __name__ == '__main__':
    main()
