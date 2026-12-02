#!/usr/bin/env python3
"""Convert a fcitx5 wbx table (code<TAB or space>word) to a Rime dict.yaml.

The source stores an explicit code for every entry, so no encoder formula is
needed: what fcitx5 ships is what Rime should contain.

By default the table is read straight out of the tarball that the build
consumes, so a fresh clone can regenerate the dictionary without any external
inputs:

    ./wbx2rime.py 0 wbx.dict.yaml

A word-frequency list is optional and only fills in the weight column. Pass it
as the third argument; entries missing from it get weight 0 and still appear,
just sorted after the weighted ones within the same code.
"""
import os
import re
import sys
import tarfile

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
DEFAULT_SRC = os.path.join(REPO, 'data', 'wbx-plus-20261202.tar.zst')


def load_freq(path):
    """A frequency list is 'word <TAB> rank' with a header line."""
    freq = {}
    with open(path, encoding='utf-8') as f:
        next(f, None)
        for line in f:
            p = re.split(r'\t+', line.strip())
            if len(p) >= 2 and p[1].isdigit():
                freq[p[0]] = int(p[1])
    return freq


def iter_source_lines(path):
    """Yield the table's lines, reading the tarball when given one."""
    if path.endswith('.zst') or tarfile.is_tarfile(path):
        # The stdlib has no zstd support, so let tar stream the member out.
        with tarfile.open(path, 'r|*') as tf:
            for member in tf:
                if not member.isfile():
                    continue
                handle = tf.extractfile(member)
                if handle is None:
                    continue
                for raw in handle:
                    yield raw.decode('utf-8', 'replace').rstrip('\n')
                return
        raise SystemExit('no regular file inside %s' % path)

    with open(path, encoding='utf-8') as f:
        for line in f:
            yield line.rstrip('\n')


def load_entries(path):
    """Collect (code, word) pairs from the [数据] section."""
    out = []
    in_data = False
    for line in iter_source_lines(path):
        if line.startswith('[数据]') or line.startswith('[Data]'):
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
    args = [a for a in sys.argv[1:]]
    limit = int(args[0]) if len(args) > 0 else 0
    out = args[1] if len(args) > 1 else 'wbx.dict.yaml'
    src = args[2] if len(args) > 2 else DEFAULT_SRC
    freq_path = args[3] if len(args) > 3 else None

    freq = load_freq(freq_path) if freq_path else {}
    entries = load_entries(src)
    if not entries:
        raise SystemExit('no entries parsed from %s' % src)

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
        lines.append('%s\t%s\t%s' % (word, code, weight_for(word, freq)))

    with open(out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')

    weighted = sum(1 for _, w in entries if w in freq)
    print('wrote %d entries to %s (%d weighted, %d unweighted)'
          % (len(entries), out, weighted, len(entries) - weighted))


if __name__ == '__main__':
    main()
