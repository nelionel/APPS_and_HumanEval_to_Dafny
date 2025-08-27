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
        _SRC = "n,k = map(int, input().split())\ns = input()\nls = sorted(list(set(s)))\nif k > n:\n    ans = s + ''.join([ls[0] for i in range(k-n)])\n    print(ans)\n    return\nc = len(ls)\nd = {}\nfor i in range(c):\n    d[ls[i]] = i\nns = []\nfor i in range(k-1,-1,-1):\n    ns.append(d[s[i]])\nr = 1\nans = []\nfor i in range(k):\n    ans.append((ns[i] + r)% c)\n    r = (ns[i] + r) // c\nans = list(reversed(ans))\nprint(''.join([ls[i] for i in ans]))"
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
