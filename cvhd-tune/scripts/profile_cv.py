"""Summarize one scalar PLUMED field. Fractions refer to saved rows only."""
import argparse
import json
from math import isfinite
from statistics import median


def read_series(path, fields, counter=None):
    if len(set(fields)) != len(fields):
        raise ValueError("Choose different fields for time, CV, bias and counter")
    rows = []
    indices = None
    with open(path, encoding="utf-8-sig") as stream:
        for number, line in enumerate(stream, 1):
            parts = line.split()
            if parts[:2] == ["#!", "FIELDS"]:
                names = parts[2:]
                if any(names.count(k) != 1 for k in fields):
                    raise ValueError(f"Check requested columns at header {number}")
                indices = [names.index(k) for k in fields]
            elif parts and not parts[0].startswith("#"):
                if indices is None or len(parts) != len(names):
                    raise ValueError(f"Missing header or wrong column count at line {number}")
                values = [float(parts[i]) for i in indices]
                if not all(map(isfinite, values)):
                    raise ValueError(f"Non-finite value at line {number}")
                if rows and values[0] <= rows[-1][0]:
                    raise ValueError("Split restarted or overlapping time series first")
                if counter and rows and values[-1] < rows[-1][-1]:
                    raise ValueError("Counter decreased. Analyse separate segments.")
                rows.append(values)
    if len(rows) < 2:
        raise ValueError("Need two or more samples")
    return tuple(zip(*rows))


def profile(args):
    fields = [args.time, args.cv]
    if args.bias:
        fields.append(args.bias)
    if args.counter:
        fields.append(args.counter)
    t, cv, *extra = read_series(args.file, fields, args.counter)
    if (args.period is None) != (args.origin is None):
        raise ValueError("Specify both --period and --origin")
    if args.period is not None:
        period = args.period
        if not isfinite(period) or period <= 0 or not isfinite(args.origin):
            raise ValueError("Require a positive finite period and a finite origin")
        cv = [abs((x - args.origin + period/2) % period - period/2) for x in cv]
    spacing = [b-a for a,b in zip(t,t[1:])]
    result = dict(samples=len(t), time_range=[t[0], t[-1]],
                  spacing_range=[min(spacing), max(spacing)])
    if args.period is not None:
        result["periodic_distance"] = dict(period=args.period, origin=args.origin)
    for label, data in [("cv", cv), ("bias", extra[0] if args.bias else None)]:
        if data is not None:
            result[label] = dict(min=min(data), median=median(data), max=max(data))
    if args.counter:
        result["counter_delta"] = extra[-1][-1] - extra[-1][0]
    for key in ("saturation", "stop"):
        limit = getattr(args, key)
        if limit is not None:
            if not isfinite(limit):
                raise ValueError("Threshold must be finite")
            hits = [x >= limit if args.side == "upper" else x <= limit for x in cv]
            result[key] = dict(threshold=limit, side=args.side,
                               sample_pct=100*sum(hits)/len(hits))
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file")
    parser.add_argument("--time", default="time")
    parser.add_argument("--cv", required=True, help="scalar field name")
    parser.add_argument("--bias", help="optional bias field")
    parser.add_argument("--counter", help="optional cumulative reset counter")
    parser.add_argument("--period", type=float, help="period of a circular CV")
    parser.add_argument("--origin", type=float, help="reference for absolute circular distance")
    parser.add_argument("--side", choices=["upper", "lower"], default="upper",
                        help="inclusive comparison for both optional thresholds")
    parser.add_argument("--saturation", type=float, help="saturation in CV or circular-distance units")
    parser.add_argument("--stop", type=float, help="deposition boundary in CV or circular-distance units")
    print(json.dumps(profile(parser.parse_args()), indent=2))
