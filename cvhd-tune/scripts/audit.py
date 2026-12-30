"""Read the CH4/Ni case format. Python 3.10+, standard library only."""
import argparse
import json
from math import sqrt
from pathlib import Path
from statistics import median


def bonds(path, start, end):
    types, events, seen = {}, {}, set()
    step = None
    with path.open('rb') as stream:
        for line in stream:
            if line.startswith(b'# Timestep'):
                if step is not None and len(seen) != count:
                    raise ValueError(f'Incomplete bond frame {step}')
                step = int(line.split()[-1])
                seen.clear()
            elif line.startswith(b'# Number of particles'):
                count = int(line.split()[-1])
            elif line.startswith(b'#') or not line.strip():
                continue
            else:
                fields = line.split(None, 2)
                atom = int(fields[0])
                seen.add(atom)
                if atom not in types:
                    types[atom] = int(fields[1])
                if types[atom] != 1 or not start <= step <= end:
                    continue
                if len(types) != count:
                    raise ValueError('Need a complete frame before production')
                data = fields[2].split()
                nh = sum(types[int(i)] == 2 for i in data[1:1 + int(data[0])])
                row = events.setdefault(atom, {'first': None, 'since': None})
                row['end_H'] = nh
                if nh < 4:
                    for key in ('first', 'since'):
                        if row[key] is None:
                            row[key] = step
                else:
                    row['since'] = None
    if step != end or len(seen) != count or len(events) != list(types.values()).count(1):
        raise ValueError('Check production bounds and bond file completeness')
    return events


def distances(path, events):
    wanted = {}
    for carbon, row in events.items():
        for key in ('first', 'since'):
            if row[key] is not None:
                wanted.setdefault(row[key], []).append((carbon, key))
    with path.open('rb') as stream:
        while wanted and stream.readline():
            step = int(next(stream))
            next(stream)
            n = int(next(stream))
            if next(stream).split()[3:] != [b'pp'] * 3:
                raise ValueError('Expected orthogonal fully periodic box')
            lengths = [float(b)-float(a) for a, b in
                       (next(stream).split() for _ in range(3))]
            if next(stream).split()[2:7] != b'id type x y z'.split():
                raise ValueError('Expected id type x y z')
            if step not in wanted:
                for _ in range(n):
                    next(stream)
                continue
            atoms = {}
            for _ in range(n):
                i, kind, x, y, z, *_ = next(stream).split()
                atoms[int(i)] = int(kind), tuple(map(float, (x, y, z)))
            for carbon, key in wanted.pop(step):
                origin = atoms[carbon][1]
                nearby = []
                for kind, point in atoms.values():
                    if kind < 3:
                        continue
                    delta = [x-y for x, y in zip(origin, point)]
                    d = sqrt(sum((u-L*round(u/L))**2 for u, L in zip(delta, lengths)))
                    nearby.append((d, kind))
                events[carbon][key+'_Ni_A'] = round(min(d for d,k in nearby if k == 6), 4)
                events[carbon][key+'_solid_A'] = round(min(nearby)[0], 4)
    if wanted:
        raise ValueError('Missing matching trajectory steps')


def audit(folder, dt, sigma):
    with (folder/'colvar').open() as stream:
        header = next(stream).split()[2:]
        keys = [header.index(k) for k in ('time', 'cv', 'mtd.bias', 'mtd.event')]
        rows = [[float(fields[i]) for i in keys] for fields in
                (line.split() for line in stream) if fields and fields[0] != '#!']
    times, cv, bias, resets = zip(*rows)
    if not all(b > a for a,b in zip(times,times[1:])):
        raise ValueError('Split concatenated runs first')
    start, end = (round(t/dt) for t in (times[0], times[-1]))
    events = bonds(folder/'bonds_1000.reaxc', start, end)
    distances(folder/'dumpreaxc_1000.lammpstrj', events)
    lost = {c:r for c,r in events.items() if r['first'] is not None}
    final = [r for r in lost.values() if r['since'] is not None]
    return dict(duration_ps=(end-start)*dt/1000, carbons=len(events), ever=len(lost),
                final=len(final), zero_H=sum(r['end_H']==0 for r in final),
                resets=resets[-1]-resets[0], bias_median=median(bias),
                saturated_pct=100*sum(x>=1 for x in cv)/len(cv),
                blocked_pct=100*sum(x>=1-4*sigma for x in cv)/len(cv),
                carbon_events=lost)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('folder', type=Path)
    parser.add_argument('--dt-fs', type=float, required=True)
    parser.add_argument('--sigma', type=float, required=True)
    args = parser.parse_args()
    print(json.dumps(audit(args.folder, args.dt_fs, args.sigma), indent=2))
