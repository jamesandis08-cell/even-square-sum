import sys, os

_EVENS = b'02468'
_INT = int

def solve(data: bytes) -> str:
    total = 0
    for token in data.split():
        if token and token[-1] in _EVENS:
            n = _INT(token)
            total += n * n
    return str(total)

def main():
    input_dir, output_dir = "/input", "/output"
    ins = os.listdir(input_dir) if os.path.isdir(input_dir) else ()
    if ins:
        os.makedirs(output_dir, exist_ok=True)
        for fname in ins:
            if fname.endswith('.in'):
                base = fname[:-3]
                with open(os.path.join(input_dir, fname), 'rb') as f:
                    data = f.read()
                result = solve(data)
                with open(os.path.join(output_dir, base + '.out'), 'w') as f:
                    f.write(result + '\n')
    else:
        print(solve(sys.stdin.buffer.read()))

if __name__ == '__main__':
    main()