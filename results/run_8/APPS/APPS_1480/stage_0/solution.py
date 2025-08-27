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
        _SRC = "n, k = map(int, input().split())\naa = [int(x) for x in input().split()]\n\nnxt = [(i + 1) % n for i in range(n)]\nprv = [(i - 1 + n) % n for i in range(n)]\n\ncur = 0\nfor z in range(k):\n    a = aa[z]\n    a %= n\n    for i in range(a):\n        cur = nxt[cur]\n    nxt[prv[cur]] = nxt[cur]\n    prv[nxt[cur]] = prv[cur]\n    print(cur + 1, end=' ')\n    cur = nxt[cur]\n    n -= 1\n"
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
