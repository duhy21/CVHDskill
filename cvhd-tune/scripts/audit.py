"""Read the CH4/Ni case format. Python 3.10+, standard library only."""
import argparse
import json
from math import sqrt, isfinite, isclose
from profile_cv import read_series
from pathlib import Path
from statistics import median


def bonds(path, start, end):
    types, events, seen = {}, {}, set()
    step = None
    with path.open('rb') as initial:
        for line in initial:
            if line.startswith(b'# Timestep') and types:
                break
            if line.strip() and not line.startswith(b'#'):
                atom, kind, _ = line.split(None, 2)
                types[int(atom)] = int(kind)
    with path.open('rb') as stream:
        for line in stream:
            if line.startswith(b'# Timestep'):
                if step is not None and len(seen) != count:
                    raise ValueError(f'Incomplete bond frame {step}')
                new_step = int(line.split()[-1])
                if step is not None and (new_step < step or new_step == step > start):
                    raise ValueError("Overlapping bond frames in production")
                step = new_step
                seen.clear()
            elif line.startswith(b'# Number of particles'):
                count = int(line.split()[-1])
            elif line.startswith(b'#') or not line.strip():
                continue
            else:
                fields = line.split(None, 2)
                atom = int(fields[0])
                seen.add(atom)
                if types[atom] != int(fields[1]):
                    raise ValueError('Atom types changed')
                if types[atom] != 1 or not start <= step <= end:
                    continue
                if len(types) != count:
                    raise ValueError('Incomplete initial type map')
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
    if not (isfinite(dt) and dt > 0 and isfinite(sigma) and sigma > 0):
        raise ValueError("Require positive finite dt and sigma")
    times, cv, bias, resets = read_series(
        folder/'colvar', ['time', 'cv', 'mtd.bias', 'mtd.event'], counter='mtd.event')
    if any(not isclose(b-a, times[1]-times[0], abs_tol=1e-6)
           for a,b in zip(times, times[1:])):
        raise ValueError("Expected uniform colvar sampling")
    if any(abs(t-round(t/dt)*dt) > 1e-6 for t in times):
        raise ValueError("Check time units and dt")
    start, end = (round(t/dt) for t in (times[0], times[-1]))
    events = bonds(folder/'bonds_1000.reaxc', start, end)
    dumps = [folder/name for name in ('dumpreaxc_1000.lammpstrj', 'dump_1000.lammpstrj')
             if (folder/name).is_file()]
    if len(dumps) != 1:
        raise ValueError('Provide exactly one matching trajectory per run directory')
    distances(dumps[0], events)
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
