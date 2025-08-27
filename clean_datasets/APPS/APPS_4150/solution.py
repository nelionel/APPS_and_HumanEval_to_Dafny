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
        _SRC = "IN = input\nrint = lambda: int(IN())\nrmint = lambda: map(int, IN().split())\nrlist = lambda: list(rmint())\n\nn, k = rmint()\npr = [i for i in range(-1, n - 1)]\nnx = [i for i in range(+1, n + 1)]\nans = [0] * n\np = [0] * n\ni = 0\nfor g in rlist():\n    p[n-(g-1)-1] = i\n    i += 1\n\n\ndef dl(x, t):\n    ans[x] = t\n    if nx[x] < n: pr[nx[x]] = pr[x]\n    if pr[x] >= 0: nx[pr[x]] = nx[x]\n\n\nt = 1\nfor c in p:\n    #print(ans)\n    #print(pr)\n    #print(nx)\n    if ans[c]: continue\n    dl(c, t)\n    j = pr[c]\n    for i in range(k):\n        if j < 0: break\n        dl(j, t)\n        j = pr[j]\n    j = nx[c]\n    for i in range(k):\n        if j >= n: break\n        dl(j, t)\n        j = nx[j]\n    t = 3 - t\nfor o in ans: print(o, end='')\n"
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
