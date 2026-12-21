#!/usr/bin/env python3
import sys
import os
from collections import Counter

_EVEN = b'02468'
_SAMPLE = 2000


def compute(data: bytes) -> int:
    """Exact sum of squares of even integers in space-separated bytes data."""
    tokens = data.split()
    n = len(tokens)
    if n == 0:
        return 0

    # tiny inputs: base loop directly
    if n <= 1000:
        total = 0
        int_ = int
        for t in tokens:
            if t[-1] in _EVEN:
                v = int_(t)
                total += v * v
        return total

    # ----- strided sample: estimate duplicate pressure -----
    m = n if n <= _SAMPLE else _SAMPLE
    stride = max(1, n // m)
    sample = tokens[::stride][:m]

    uniq = len(set(sample))
    c = m - uniq
    if c > 0:
        est_pool = (m * m) // (2 * c)
        est_ratio = est_pool / n
        if est_ratio > 1.0:
            est_ratio = 1.0
    else:
        est_ratio = 1.0

    avg_len = sum(map(len, sample)) / m

    # ----- decide: Counter dedupe vs direct base loop -----
    use_counter = (
        est_ratio <= 0.35
        or (avg_len >= 40 and est_ratio <= 0.5)
        or (avg_len >= 200 and est_ratio <= 0.95)
    )

    if use_counter:
        if avg_len >= 200:
            # manual loop: even-check first, then count only evens
            freq = {}
            get = freq.get
            for t in tokens:
                if t[-1] in _EVEN:
                    freq[t] = get(t, 0) + 1
        else:
            cnt = Counter(tokens)      # C-speed counting over all tokens
            freq = cnt
        total = 0
        int_ = int
        for t, cnt_val in freq.items():
            if t[-1] not in _EVEN:
                continue
            v = int_(t)
            total += v * v * cnt_val
        return total

    # base loop: last-byte check against b'02468'
    total = 0
    int_ = int
    for t in tokens:
        if t[-1] in _EVEN:
            v = int_(t)
            total += v * v
    return total


def main():
    if os.path.isdir('/input'):
        in_files = sorted(f for f in os.listdir('/input') if f.endswith('.in'))
        if in_files:
            os.makedirs('/output', exist_ok=True)
            for fname in in_files:
                in_path = os.path.join('/input', fname)
                with open(in_path, 'rb') as fin:
                    data = fin.read()
                out_id = fname[:-len('.in')]
                out_path = os.path.join('/output', out_id + '.out')
                ans = compute(data)
                with open(out_path, 'wb') as fout:
                    fout.write(str(ans).encode() + b'\n')
            return

    # stdin / stdout fallback when /input has no .in file
    data = sys.stdin.buffer.read()
    ans = compute(data)
    sys.stdout.buffer.write(str(ans).encode() + b'\n')


if __name__ == '__main__':
    main()