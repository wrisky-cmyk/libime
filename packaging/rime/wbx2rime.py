#!/usr/bin/env python3
"""Convert a fcitx5 wbx table (code<TAB or space>word) to a Rime dict.yaml.

The source stores an explicit code for every entry, so no encoder formula is
needed: what fcitx5 ships is what Rime should contain.
"""
import re, sys

FREQ_FILE = '/tmp/corp/cycb.txt'
SRC       = '/tmp/wbx_src.txt'

def load_freq(path):
    """cycb.txt is 'word \\t rank' with a header line."""
    freq = {}
    with open(path, encoding='utf-8') as f:
        next(f, None)
        for line in f:
            p = re.split(r'\t+', line.strip())
            if len(p) >= 2 and p[1].isdigit():
                freq[p[0]] = int(p[1])
    return freq

def load_entries(path):
    out, in_data = [], False
    with open(path, encoding='utf-8') as f:
        for line in f:
            line = line.rstrip('\n')
            if line.startswith('[数据]'):
                in_data = True
                continue
            if not in_data:
                continue
            p = line.split(' ', 1)
            if len(p) == 2 and re.fullmatch(r'[a-y]+', p[0]):
                out.append((p[0], p[1]))
    return out

def weight_for(word, freq):
    """Map a rank (1 = most common) to a positive weight; 0 when unknown.

    Rime sorts descending by weight. The divisor keeps the curve smooth
    enough that neighbouring ranks stay distinguishable without pushing the
    rare tail to zero.
    """
    r = freq.get(word)
    if r is None:
        return 0
    return max(1, 200_000_000 // (r + 10))

def main():
    limit = int(sys.argv[1]) if len(sys.argv) > 1 else 0
    out   = sys.argv[2] if len(sys.argv) > 2 else '/tmp/wbx.dict.yaml'

    freq    = load_freq(FREQ_FILE)
    entries = load_entries(SRC)
    if limit:
        # Keep a balanced sample: the most common words plus a slice of the
        # rest, so the file exercises both the freq and the no-freq path.
        known = [e for e in entries if e[1] in freq]
        known.sort(key=lambda e: freq[e[1]])
        unknown = [e for e in entries if e[1] not in freq]
        half = limit // 2
        entries = known[:half] + unknown[:limit - half]

    lines = [
        '# Rime dictionary: wbx',
        '# encoding: utf-8',
        '#',
        '# Converted from the fcitx5 wbx table. Every entry carries the code it',
        '# had there, so no encoder rules are applied.',
        '---',
        'name: wbx',
        'version: "20261202"',
        'sort: by_weight',
        'columns:',
        '  - text',
        '  - code',
        '  - weight',
        '...',
        '',
    ]
    for code, word in entries:
        lines.append(f'{word}\t{code}\t{weight_for(word, freq)}')
    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')
    print(f'wrote {len(entries)} entries to {out}')

if __name__ == '__main__':
    main()
