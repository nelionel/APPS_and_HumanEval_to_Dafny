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
        _SRC = "n, m = [int(x) for x in input().split()]\n\na = [int(x) for x in input().split()]\nb = [int(x) for x in input().split()]\n\nmult = 1\nmod = 10 ** 9 + 7\nres = 0\n\nm_inv = pow(m, mod - 2, mod)\n\nfor x, y in zip(a, b):\n    if x and y:\n        if x > y:\n            res += mult\n            res %= mod\n            break\n        elif x == y:\n            continue\n        else:\n            break\n    elif x:\n        res += mult * (x-1) * m_inv % mod\n        res %= mod\n        mult = mult * m_inv % mod\n    elif y:\n        res += mult * (m - y) * m_inv % mod\n        res %= mod\n        mult = mult * m_inv % mod\n    else:\n        res += mult * m * (m - 1) // 2 * m_inv * m_inv % mod\n        res %= mod\n        mult = mult * m_inv % mod\nprint(res)\n"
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
