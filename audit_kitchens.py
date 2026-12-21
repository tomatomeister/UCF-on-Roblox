"""Check the twelve Tower III model kitchens against the 1.14 fixture revision."""
import json
from collections import Counter
from pathlib import Path
import zipfile
import numpy as np

MODEL = 'world/Buildings/a315870026.model.json'
EXPECTED = {'Kitchen drawer': 4, 'Shaker door': 4, 'Upper door': 6,
            'Bridge door': 1, 'Burner ring': 20, 'Drain flange': 2,
            'Sink bowl': 2, 'Tap arch': 10}
FIXTURES = set(EXPECTED) | {'Base cabinet', 'Countertop', 'Sink apron',
                           'Basin wall', 'Sink rim', 'Bridge cabinet', 'Oven',
                           'Dishwasher', 'Refrigerator', 'Upper cupboard', 'Cooktop'}


def check(model, archive=None):
    items = model['Children']
    ovens = [o for o in items if o['Name'] == 'Oven']
    assert len(ovens) == 12
    parts = [o for o in items if o['Name'] in EXPECTED]
    for oven in ovens:
        frame = oven['Properties']['CFrame']
        origin, rotation = np.array(frame[:3]), np.array(frame[3:]).reshape(3, 3)
        counts = Counter()
        for part in parts:
            properties = part['Properties']
            xyz = rotation.T @ (np.array(properties['CFrame'][:3]) - origin) / 3.57
            x, y, z = xyz
            if -.5 < y < 2.1 and abs(x) < 2.6 and abs(z) < .6:
                name = part['Name']
                counts[name] += 1
                if name == 'Sink bowl':
                    assert y < .3
                elif name == 'Burner ring':
                    assert properties['CFrame'][6] > .999 and .49 < y < .53
        assert counts == EXPECTED, counts
    if archive is not None:
        with zipfile.ZipFile(archive) as source:
            reference = json.loads(source.read(MODEL))['Children']
        def signature(objects):
            return Counter(json.dumps(o, sort_keys=True) for o in objects if o['Name'] in FIXTURES)
        assert signature(reference) == signature(items), 'Kitchen fixtures changed since 1.14; review the intended revision'
        print('1.14 fixture geometry matches exactly')
    print('12 kitchen component and dimension checks passed')


if __name__ == '__main__':
    archive = Path('UCF Source 1.14.zip')
    check(json.loads(Path(MODEL).read_bytes()), archive if archive.exists() else None)
