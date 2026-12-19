"""Check the published research snapshot without network services."""
import csv
import hashlib
from pathlib import Path

root = Path(__file__).resolve().parent


def check(condition, why):
    if not condition:
        raise SystemExit(why)


def rows(name):
    with (root / 'data' / name).open(encoding='utf-8-sig', newline='') as f:
        return list(csv.DictReader(f))


def main():
    records = (root / 'SHA256SUMS').read_text().splitlines()
    files = {p.relative_to(root).as_posix() for sub in ['data']
             for p in (root / sub).rglob('*') if p.is_file()}
    for record in records:
        digest, name = record.split('  ', 1)
        check(name in files, f'Missing or repeated file {name}')
        files.remove(name)
        check(hashlib.sha256((root / name).read_bytes()).hexdigest() == digest,
              f'Content changed in {name}')
    check(not files and len(records) == 7, 'Check the public data inventory')
    check([r['version'] for r in rows('pilots.csv')] == [f'0.{n}' for n in range(3, 67)],
          'Unexpected pilot order or count')
    blocks = rows('coexecution/blocks.csv')
    check([r['pilot'] for r in blocks] == ['0.4', '0.50'], 'Replay IDs changed')
    for r, expected in zip(blocks, [(1.09, 21.96), (1.13, 22.42)]):
        check(r['backend'] == 'CPU' and r['arithmetic_mismatches'] == '0'
              and r['proof_pending_at_receipt'] == r['peer_accepted']
              == r['challenge_change_rejected'] == 'True', 'Recheck the replay results')
        check(tuple(round(float(r[k]), 2) for k in ('layer_received_s', 'peer_s')) == expected,
              'Recheck the timing summary')
    controls = rows('coexecution/control.csv')
    check(len(controls) == 4 and {
        r['path']: (int(r['changed_sums']), int(r['changed_tile_hashes'])) for r in controls
    } == {'duplicate_unmodified': (0, 0), 'shared': (1, 1),
          'service_only': (1, 0), 'work_only': (0, 1)}, 'Recheck control data')
    print('Verified seven data files, 64 CPU pilots, two replays and four controls.')


if __name__ == '__main__':
    main()
