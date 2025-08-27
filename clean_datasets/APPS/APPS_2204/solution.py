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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nt = int(input())\nfor test in range(t):\n    if test:\n        input()\n    n, m = list(map(int, input().split()))\n    a = [-1] * m\n    b = [-1] * m\n\n    for i in range(m):\n        a[i], b[i] = list(map(int, input().split()))\n\n    l = [(a[i],0,i) for i in range(m)] + [(b[i],1,i) for i in range(m)]\n    l.sort(reverse = True)\n    \n    count = 0\n    tot = 0\n    best = 0\n    used = [False] * m\n    for good, typ, ind in l:\n        if typ == 0:\n            count += 1\n            tot += good\n            used[ind] = True\n            if count == n:\n                best = max(best, tot)\n                break\n        else:\n            curr = tot\n            curr += good * (n - count)\n            if not used[ind]:\n                curr -= good\n                curr += a[ind]\n            best = max(curr,best)\n    print(best)\n"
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
