"""The lasting forms of the table, and the pairing rule checked against them. Run: `python -m framework.check_model`.

Reconstructed 10 Dec 2026. `configurations.run` imports `check_model.table`, but the module was not in the repository,
so `python -m framework.configurations` stopped at the import. `table()` is what that call needs; `check()` is the
"lasting forms" row of the README, so that row can be run.

    table()   for each kind x, the extras (W - 2x) of the forms data/stability_order.csv lists as stable
    check()   every lasting form with W >= 2x must hold by the pairing rule (`model.holds`); it also lists the forms
              the rule holds that the table does not list as stable, and the stable forms the rule does not reach

Not covered, by the pairing rule or by the masses: forms with W < 2x. Up to x = 30 these are H-1 (the unit, the break
described alone) and He-3.
"""
import csv, os


def table(xmax=None):
    """{x: set of extras W - 2x} for the stable forms of the table (negative extras included: callers skip them)."""
    here = os.path.dirname(os.path.abspath(__file__))
    out = {}
    with open(os.path.join(here, '..', 'data', 'stability_order.csv'), encoding='utf-8') as f:
        for r in csv.DictReader(f):
            if r['status'].startswith('stable'):
                x, W = int(r['kind']), int(r['weight'])
                if xmax is None or x <= xmax:
                    out.setdefault(x, set()).add(W - 2 * x)
    return out


def check(xmax=20):
    """(held, total, extra forms, forms not covered) for x = 1 .. xmax."""
    from .model import holds
    L = table(xmax)
    held = total = 0
    extra, below = [], []
    for x in range(1, xmax + 1):
        for e in sorted(L.get(x, ())):
            if e < 0:
                below.append((x, 2 * x + e))
                continue
            total += 1
            held += bool(holds(x, e))
        for e in range(0, x + 1):
            if holds(x, e) and e not in L.get(x, ()):
                extra.append((x, 2 * x + e))
    return held, total, extra, below


def main():
    held, total, extra, below = check()
    print(f'lasting forms, x = 1 to 20, W >= 2x: {held} of {total} hold by the pairing rule')
    print('forms the rule holds that the table does not list as stable (x, W):', extra)
    print('stable forms with W < 2x, not covered (x, W):', below)


if __name__ == '__main__':
    main()
