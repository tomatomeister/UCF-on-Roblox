"""Build and validate offline in an isolated candidate directory."""
import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path
from tempfile import mkdtemp, NamedTemporaryFile

ROOT = Path(__file__).resolve().parent
PYTHON = Path(sys.executable).absolute()
ROJO = PYTHON.parent / 'rojo'
PLATFORM = {'darwin': 'macOS', 'linux': 'Linux'}.get(sys.platform, sys.platform)
EXPORTS = ('generated.csv', 'inventory.csv', 'walk.csv', 'parking.csv',
           'destinations.csv', 'flags.txt', 'evidence.csv', 'refinements.csv')


def run(folder, *args):
    print('+', ' '.join(map(str, args)), flush=True)
    subprocess.run(args, cwd=folder, check=True)


def update_latest(place):
    """Atomically refresh the root candidate after a successful build."""
    with place.open('rb') as source:
        if source.read(8) != b'<roblox!':
            raise ValueError(f'Invalid Roblox place: {place}')
        source.seek(0)
        with NamedTemporaryFile(dir=ROOT, prefix='.UCF-Latest-', delete=False) as target:
            shutil.copyfileobj(source, target)
            target.flush()
            os.fsync(target.fileno())
        Path(target.name).replace(ROOT / 'UCF-Latest.rbxl')
    print('Latest local build:', ROOT / 'UCF-Latest.rbxl', flush=True)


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
                   'audit_union.py',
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
    note = (f'# {PLATFORM} candidate — offline validation only\n\n'
            f'This candidate was generated or assembled on {PLATFORM}. Studio Edit and Play '
            'checks remain pending. Included Studio screenshots and the historical '
            'testing notes are from earlier Mac builds.\n\n')
    testing = release / 'Testing.md'
    testing.write_text(note + testing.read_text())
    for script in ('parking_review.py', 'campus_guide.py', 'comparison.py', 'coverage.py'):
        run(folder, PYTHON, script)
    plans = folder / 'tmp/union-plans'
    if plans.is_dir():
        shutil.copytree(plans, release / 'UnionPlans', dirs_exist_ok=True)
        page = release / 'Explore.html'
        html = page.read_text()
        links = '<p>Student Union offline collision plans: ' + ' · '.join(f'<a href="UnionPlans/floor-{floor}.png">Floor {floor}</a>' for floor in (1,2,3)) + '</p>'
        page.write_text(html.replace('<header id="top">', '<header id="top">'+links, 1))
    for name in ('Explore.html', 'Compare.html'):
        page = release / name
        html = page.read_text()
        header = '<header id="top">' if name == 'Explore.html' else '<header>'
        page.write_text(html.replace(header, header+f'<p><strong>Historical Studio captures. {PLATFORM} candidate playtesting pending.</strong></p>', 1))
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
    parser.add_argument('--union-interior', action='store_true', help='Preserve the existing Union shell when regenerating its interior')
    args = parser.parse_args()
    if args.union_interior and args.building != ['a308490528']:
        parser.error('--union-interior requires --building a308490528')
    if args.command == 'build' and not args.full and not args.building:
        (ROOT / 'tmp').mkdir(exist_ok=True)
        folder = Path(mkdtemp(prefix='build-', dir=ROOT / 'tmp'))
        place=folder / 'UCF-Explorer-1.31.rbxl'
        run(ROOT, ROJO, 'build', '-o', place)
        update_latest(place)
        return
    folder = snapshot()
    if args.full:
        run(folder, PYTHON, 'build.py')
        run(folder, PYTHON, 'tour.py')
    elif args.building:
        options = [arg for ident in args.building for arg in ('--building', ident)]
        if args.union_interior:
            options.append('--union-interior')
        run(folder, PYTHON, 'build.py', *options)
    if args.command == 'build':
        place=folder / 'UCF-Explorer-1.31.rbxl'
        run(folder, ROJO, 'build', '-o', place)
        update_latest(place)
    else:
        validate(folder)
        if args.command == 'package':
            package(folder)
            update_latest(folder / 'release/1.31/UCF-Explorer-1.31.rbxl')
    print('Candidate output:', folder)


if __name__ == '__main__':
    main()
