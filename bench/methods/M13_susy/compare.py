"""Join reference rows and report quadrature convergence for the computed models."""

import csv
from pathlib import Path


VARIANTS = ('diffuson', 'one_loop', 'rg_clock')
SELECTED = (
    (1, 10, 4), (1, 10, 16), (1, 10, 64), (1, 10, 128),
    (2, 10, 16), (2, 10, 32), (2, 10, 64), (2, 10, 128),
    (4, 10, 8), (4, 10, 16), (4, 10, 64), (4, 3, 32), (4, 0, 64),
    (8, 10, 16), (8, 10, 32), (16, 10, 32), (16, 0, 32),
)


def grid_key(row):
    return int(row['W']), int(row['R']), float(row['t'])


def read_csv(path):
    with open(path, newline='') as stream:
        return list(csv.DictReader(stream))


def main():
    reference_paths = sorted(Path.cwd().glob('reference_mc_*.csv'))
    reference_paths.append(Path('../../reference/reference_v0.csv'))
    references = {}
    for path in reference_paths:
        for row in read_csv(path):
            count = int(row['samples'] if 'samples' in row else row['n_samples'])
            key = grid_key(row)
            if path.name == 'reference_v0.csv' and key[0] not in (1, 2, 4):
                continue
            if key not in references or count > references[key][2]:
                references[key] = (float(row['P_esc']), float(row['stderr']), count, path.name)

    variant_values = {variant: {} for variant in VARIANTS}
    for row in read_csv('results.csv'):
        variant_values[row['variant']][grid_key(row)] = float(row['P_esc'])
    with open('comparison.csv', 'w', newline='') as stream:
        writer = csv.writer(stream)
        writer.writerow(('W', 'R', 't', 'P_reference', 'stderr_reference', 'N_reference', 'source', *VARIANTS))
        for key, reference in sorted(references.items()):
            if key in variant_values['diffuson']:
                writer.writerow((*key, *reference, *(variant_values[v][key] for v in VARIANTS)))

    print('| W | R | t | MC (SE) | Diffuson | One loop | RG clock |')
    print('|--:|--:|--:|--:|--:|--:|--:|')
    for key in SELECTED:
        if key in references:
            mean, se, _, _ = references[key]
            predictions = ' | '.join(f'{variant_values[v][key]:.6g}' for v in VARIANTS)
            print(f'| {key[0]} | {key[1]} | {key[2]} | {mean:.6g} ({se:.2g}) | {predictions} |')

    if Path('results_refined.csv').exists():
        max_changes = {v: (0.0, None) for v in VARIANTS}
        max_moderate_loop_change = 0.0
        for row in read_csv('results_refined.csv'):
            v = row['variant']
            key = grid_key(row)
            discrepancy = abs(variant_values[v][key] - float(row['P_esc']))
            if discrepancy > max_changes[v][0]:
                max_changes[v] = (discrepancy, key)
            if v == 'one_loop' and key[0] <= 4:
                max_moderate_loop_change = max(discrepancy, max_moderate_loop_change)
        print('Maximum changes when all three quadrature orders are doubled:', max_changes)
        print('Maximum one-loop difference at W <= 4:', max_moderate_loop_change)


if __name__ == '__main__':
    main()
