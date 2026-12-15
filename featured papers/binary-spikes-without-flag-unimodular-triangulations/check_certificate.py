"""Run python3 check_certificate.py from any directory. No packages required."""
from itertools import product
from pathlib import Path
from resolution import check_stream, encode_clause
from spike_cnf import four_leg_cnf

def main():
    _, clauses, (pair, triple) = four_leg_cnf()
    if len(pair) != 2 or len(triple) != 6 or pair not in clauses or triple not in clauses:
        raise ValueError('invalid division into cases')
    database = list(map(encode_clause, clauses))
    folder = Path(__file__).resolve().parent / 'proof'
    steps = references = 0
    for i, (a,b) in enumerate(product(pair, triple), 1):
        proof = folder / f'case_{i:02d}.xz'
        learned, premises = check_stream(proof, database, (a,b))
        print(f'Case {i:2d}: derived the empty clause in {learned:,} inferences.', flush=True)
        steps += learned
        references += premises
    print(f'All 12 cases verified. {len(clauses):,} geometric clauses, '
          f'{steps:,} inferences and {references:,} premise references.')

if __name__=='__main__':
    main()
