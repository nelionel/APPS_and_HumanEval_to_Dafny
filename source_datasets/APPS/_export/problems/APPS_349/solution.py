import sys, os, math
from io import StringIO

def solve(stdin_input: str) -> str:
    _old_stdin = sys.stdin
    _old_stdout = sys.stdout
    _buf = stdin_input if isinstance(stdin_input, str) else str(stdin_input)
    if not _buf.endswith('\n'): _buf = _buf + '\n'
    sys.stdin = StringIO(_buf)
    sys.stdout = StringIO()
    try:
        _SRC = "def main():\n    from sys import stdin, stdout\n\n    def read():\n        return stdin.readline().rstrip('\\n')\n\n    def read_array(sep=None, maxsplit=-1):\n        return read().split(sep, maxsplit)\n\n    def read_int():\n        return int(read())\n\n    def read_int_array(sep=None, maxsplit=-1):\n        return [int(a) for a in read_array(sep, maxsplit)]\n\n    def write(*args, **kwargs):\n        sep = kwargs.get('sep', ' ')\n        end = kwargs.get('end', '\\n')\n        stdout.write(sep.join(str(a) for a in args) + end)\n\n    def write_array(array, **kwargs):\n        sep = kwargs.get('sep', ' ')\n        end = kwargs.get('end', '\\n')\n        stdout.write(sep.join(str(a) for a in array) + end)\n\n    n, m = read_int_array()\n    minm, maxm = [], []\n    for _ in range(n):\n        minm.append(read_int_array())\n    for _ in range(n):\n        maxm.append(read_int_array())\n\n    for r in range(n):\n        for c in range(m):\n            minx = min(minm[r][c], maxm[r][c])\n            maxx = max(minm[r][c], maxm[r][c])\n            if r:\n                if minx <= minm[r-1][c] or maxx <= maxm[r-1][c]:\n                    write(\"Impossible\")\n                    return\n            if c:\n                if minx <= minm[r][c-1] or maxx <= maxm[r][c-1]:\n                    write(\"Impossible\")\n                    return\n            minm[r][c] = minx\n            maxm[r][c] = maxx\n    write(\"Possible\")\n\nmain()\n"
        _env = {'__name__': '__main__'}
        try:
            exec(compile(_SRC, '<apps_solution>', 'exec'), _env)
        except SystemExit:
            pass
        return sys.stdout.getvalue()
    except Exception:
        return sys.stdout.getvalue()
    finally:
        sys.stdin = _old_stdin
        sys.stdout = _old_stdout
