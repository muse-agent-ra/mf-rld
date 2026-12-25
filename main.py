# Run-length decoder: split letters and counts with bytes.translate,
# then expand each letter by its count and join.
import os

# Precomputed single-byte objects: _SINGLE[ch] avoids rebuilding
# bytes((ch,)) for every pair during expansion.
_SINGLE = [bytes((i,)) for i in range(256)]


def main():
    inp = os.environ.get('MAKEFUN_INPUT_DIR') or '/input'
    outdir = os.environ.get('MAKEFUN_OUTPUT_DIR') or '/output'
    name = next(n for n in os.listdir(inp) if n.endswith('.in'))
    with open(os.path.join(inp, name), 'rb') as f:
        data = f.read()
    if data.endswith(b'\n'):
        data = data[:-1]
    letters = data.translate(None, b'0123456789')
    table = bytes.maketrans(b'abcdefghijklmnopqrstuvwxyz', b' ' * 26)
    counts = data.translate(table).split()
    out = b''.join(_SINGLE[ch] * int(c) for ch, c in zip(letters, counts))
    outname = name[:-3] + '.out'
    with open(os.path.join(outdir, outname), 'wb') as f:
        f.write(out)
        f.write(b'\n')


main()
