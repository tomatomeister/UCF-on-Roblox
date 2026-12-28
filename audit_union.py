"""Offline plan and dimensional checks for the serialized Student Union.

Adapted from the retained cache/stage131/inspect_union.py plan diagnostic.
The walkable-space calculation is a planar clearance estimate; use the
Studio Edit and Play tests for physical collision and interactive checks.
"""
import argparse
import json
from collections import Counter
from pathlib import Path
from itertools import product

import numpy as np
import pyproj
from PIL import Image, ImageDraw
import shapely as S
from union_space import U, floors, rooms, ft, local, rel, xy, world, polar
from student_union import upper
from union_atrium import opening, stair_hole
from union_dining import stair_space

MODEL = Path('world/Buildings/a308490528.model.json')
# Visitors can reach each landmark within an open corridor or seating aisle.
LANDMARKS = (
    {'Main entrance': (-5.62, -17.11), 'Atrium': (-11.54, -3.06),
     'Elevators': (-21.79, -10.53), 'Pegasus Ballroom': (-76.68, -1.21),
     'Food court': (-12.14, 15.98), 'Knights Mall': (-32, -31),
     'Reflection Room': (-43.48,-24.1),
     'Information desk': (5.5, -3.6), 'LaunchPad entry': (-18.5, -20.756),
     'Knight Stop entry': (-18.5, -28.108)},
    {'Elevators': (-21.79, -10.53), 'Key West': (15.51, 24.3),
     'Starbucks': (-24.63, 3.46), 'Food hall': (-16.9, 29.04),
     'Ginsburg Lounge': (-34.58, -33.71), 'Sanibel': (-3.77, 21.24),
     'Sand Key': (.44, 40.82), 'Garden Key': (12.60, 40.82),
     'Pensacola': (25.67, 40.82), 'Cedar Key': (37.06, 33.53),
     'Egmont Key': (37.06, 24.08), 'Siesta Key': (34.25, 15.80)},
    {'Elevators': (-21.79, -10.53), 'Cape Florida': (15.51, 24.3),
     'Charge On Chamber': (-26.05, 17.67), 'Open study': (-32, -30)},
)


def footprint():
    data = json.loads(Path('cache/features.json').read_text())
    source = next(w for key, tags, w, *_ in data if key == 'a308490528')
    projection = pyproj.Transformer.from_crs(4326, '+proj=aeqd +lat_0=28.602 +lon_0=-81.2 +datum=WGS84 +units=m', always_xy=True)
    return S.transform(S.from_wkt(source), projection.transform, interleaved=False)


def geometry(item, datum):
    p = item['Properties']
    frame = np.array(p['CFrame'])
    center = frame[:3] / 3.57
    rotation = frame[3:].reshape(3, 3)
    half = np.array(p['Size']) / 7.14
    axes = rotation * half
    height = np.abs(axes[1]).sum()
    q = rel(complex(center[0], -center[2]))
    def point(v):
        return xy(q + complex(v[0], -v[2]) / U)
    if item['ClassName'] == 'WedgePart' and abs(rotation[1, 0]) > .999:
        poly = S.Polygon([point(y * axes[:, 1] + z * axes[:, 2]) for y, z in ((-1, -1), (1, 1), (-1, 1))])
    elif p.get('Shape') == 'Cylinder' and abs(rotation[1, 0]) > .999:
        poly = S.Point(*xy(q)).buffer(max(half[1:]), quad_segs=12)
    else:
        poly = S.MultiPoint([point(axes @ signs) for signs in product((-1, 1), repeat=3)]).convex_hull
    return item['Name'], center[1] - datum - height, center[1] - datum + height, poly, item['ClassName']


def draw_plan(out, floor, shell, surfaces, obstacles, connected, unreachable):
    scale = 7
    x0, y0, x1, y1 = -110, -50, 55, 50
    canvas = Image.new('RGB', (int((x1-x0)*scale), int((y1-y0)*scale)+54), '#232937')
    draw = ImageDraw.Draw(canvas)
    def pixel(p):
        return round((p[0]-x0)*scale), round((y1-p[1])*scale)+34
    def shape(geom, fill, outline=None):
        for polygon in S.get_parts(geom):
            if polygon.geom_type != 'Polygon':
                continue
            draw.polygon([pixel(p) for p in polygon.exterior.coords], fill, outline)
            for hole in polygon.interiors:
                draw.polygon([pixel(p) for p in hole.coords], '#232937')
    draw.text((10, 10), f'Student Union | floor {floor+1} | offline collision plan | 1 m = {scale} px', 'white')
    shape(shell, '#b1a99b')
    shape(surfaces, '#eee9dd')
    for name, lo, hi, poly, cls in obstacles:
        shape(poly, '#d0a02e' if cls == 'Seat' else '#93684c')
    for polygon in S.get_parts(connected):
        for ring in S.get_rings(polygon):
            draw.line([pixel(p) for p in ring.coords], fill='#288d82', width=2)
    for name, p in LANDMARKS[floor].items():
        x, y = pixel(p)
        color = '#d33a4a' if name in unreachable else '#116e70'
        draw.ellipse((x-3,y-3,x+3,y+3), color)
        draw.text((x+5,y-6), name, color, stroke_width=1, stroke_fill='white')
    draw.line((12,canvas.height-14,12+10*scale,canvas.height-14),fill='white',width=3)
    draw.text((15+10*scale,canvas.height-19),'10 m', 'white')
    out.mkdir(parents=True, exist_ok=True)
    canvas.save(out / f'floor-{floor+1}.png')


def analyze(out):
    model = json.loads(MODEL.read_text())['Children']
    door = next(i for i in model if i['Name'] == 'Sliding entry')
    datum = door['Properties']['CFrame'][1] / 3.57 - 1.55
    all_geometry = [(item, geometry(item, datum)) for item in model if 'CFrame' in item['Properties']]
    raw = [g for item,g in all_geometry if item['Properties'].get('CanCollide', True)]
    outline = footprint()
    failed = []
    # The published schedule is an independent dimensional reference.
    meeting = [('Sanibel',-3.771,21.238,1j,26,15,11,14),
               ('Sand Key',.438,40.817,1,28,24,9,0),
               ('Garden Key',12.597,40.817,1,50,24,9,0),
               ('Pensacola',25.666,40.817,1,34,24,9,18),
               ('Cedar Key',37.062,33.532,-1j,25,22,9,0),
               ('Egmont Key',37.062,24.083,-1j,35,22,9,0),
               ('Siesta Key',37.062,15.802,-1j,17,22,9,12)]
    for label,x,y,axis,w,d,h,seats in meeting:
        center=S.Point(x,y)
        item,carpet=min(((item,g) for item,g in all_geometry if g[0]=='Meeting carpet'),key=lambda pair:pair[1][3].centroid.distance(center))
        assert carpet[3].centroid.distance(center)<.002, label
        size=item['Properties']['Size']
        assert np.allclose([size[0]/3.57,size[2]/3.57],[w*ft,d*ft],atol=.001),label
        ceiling=min((g for _,g in all_geometry if g[0]=='Acoustic ceiling'),key=lambda g:g[3].centroid.distance(center))
        assert ceiling[3].centroid.distance(center)<.002 and abs(ceiling[1]-carpet[2]-h*ft)<.002,label
        if seats:
            assert sum(g[0]=='Seminar chair' and carpet[3].covers(g[3]) for g in raw)==seats,label
    chamber={'Committee seat':5,'Conference seat':18,'Classroom seat':58,'Theater seat':26}
    assert Counter(g[0] for g in raw if g[0] in chamber)==chamber
    assert sum(item['Name']=='Conference microphone' for item in model)==81
    platform=S.union_all([g[3] for _,g in all_geometry if g[0]=='Charge On floor'])
    frame=-26.054+17.671j
    axis=polar(.798)
    extent=world(platform,-frame/axis,axis.conjugate()).bounds
    assert np.allclose([extent[2]-extent[0],extent[3]-extent[1]],[50*ft,55*ft],atol=.015), extent
    chamber_floor=max(g[2] for _,g in all_geometry if g[0]=='Charge On floor')
    chamber_ceiling=min(g[1] for _,g in all_geometry if g[0]=='Chamber ceiling')
    assert abs(chamber_ceiling-chamber_floor-15*ft)<.002
    seat_names=set(chamber)|{'Bar stool','Coffee lounge seat','Seminar chair','Dining chair','Café chair'}
    tree=S.STRtree([g[3] for g in raw])
    conflicts=[]
    for seat in raw:
        if seat[0] not in seat_names:continue
        if seat[0] in chamber:
            assert platform.buffer(.015).covers(seat[3]),seat[0]
        for i in tree.query(seat[3],predicate='intersects'):
            other=raw[i]
            if other is seat or min(seat[2],other[2])-max(seat[1],other[1])<.006:continue
            if seat[3].intersection(other[3]).area>.001:conflicts.append((seat[0],other[0]))
    assert not conflicts,Counter(conflicts)
    print('Seven meeting-room dimensions, three board-room counts, 107 chamber seats and seat clearance verified')
    for name, (_, _, width, depth, height) in rooms.items():
        item,slab = next((item,g) for item,g in all_geometry if g[0] == name+' floor')
        size = item['Properties']['Size']
        assert np.allclose([size[0]/3.57,size[2]/3.57],[width,depth],atol=.001)
        center = slab[3]
        heights = [lo-slab[2] for item,(n,lo,hi,p,c) in all_geometry if n=='Ceiling well' and center.covers(p.centroid) and 0<lo-slab[2]<height+1.5]
        assert len(heights)==(9 if name=='Pegasus' else 4) and np.allclose(heights,height,atol=.002), (name,heights)
    for f,z in enumerate(floors):
        shell = local(outline) if f==0 else upper(outline,f).difference(opening(f).union(stair_hole()).union(stair_space() if f==1 else S.Polygon()))
        surfaces = S.union_all([poly for n,lo,hi,poly,c in raw if n in ('Section','Union carpet') and abs(hi-z)<.015])
        coverage = surfaces.intersection(shell).area / shell.area
        obstacles = [g for g in raw if g[1]-z<2.12 and g[2]-z>.22 and g[0] not in ('Sliding entry','Tread','Half landing') and g[4]!='WedgePart']
        solid = S.union_all([g[3] for g in obstacles])
        free = shell.intersection(surfaces.buffer(.015)).difference(solid).buffer(-.35, quad_segs=3)
        regions = sorted(S.get_parts(free), key=lambda p: -p.area)
        connected = regions[0]
        unreachable = {name: round(connected.distance(S.Point(*p)),2) for name,p in LANDMARKS[f].items() if connected.distance(S.Point(*p))>2.0}
        if f==0:
            for label,p in {"LaunchPad interior":(-16.6,-20.756),"Knight Stop interior":(-16.6,-28.108),"Reflection Room interior":(-43.48,-24.1)}.items():
                gap=connected.distance(S.Point(*p))
                if gap>.08:unreachable[label]=round(gap,2)
        if f==1:
            for label,x,y,axis,w,d,h,seats in meeting:
                entry=complex(x,y)+axis*1j*(-d*ft/2+.52)
                gap=connected.distance(S.Point(*xy(entry)))
                if gap>.08:unreachable[label+' entry']=round(gap,2)
        seats = [g for g in obstacles if g[4]=='Seat']
        support=surfaces.buffer(.03)
        unsupported = [g[0] for g in seats if not support.covers(g[3])]
        print(f'Floor {f+1}: surface coverage {coverage:.2%}; main walkable region {connected.area:.1f} m²; {len(seats)} seats; unsupported {Counter(unsupported)}; isolated landmarks {unreachable}')
        if coverage<.99 or unsupported or unreachable:
            failed.append(f+1)
        draw_plan(out,f,shell,surfaces,obstacles,connected,unreachable)
    print('Floor plans:',out)
    return failed


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=Path('tmp/union-plans'))
    args=parser.parse_args()
    failures=analyze(args.out)
    assert not failures, f'Review floors {failures}'
