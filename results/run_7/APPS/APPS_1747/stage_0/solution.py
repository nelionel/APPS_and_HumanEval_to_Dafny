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
        _SRC = "import sys\nn, m = list(map(int, sys.stdin.readline().split()))\nvis = [0] * 1000005\nnum = list(map(int, sys.stdin.readline().split()))\nflag = 0\ntemp = num[0]\nfor i in range(n):\n    if num[i] != temp:\n        flag = 1\n        break\nif flag == 0:\n    print(\"{0} {1}\".format(1, n))\nelse:\n    l = 0\n    r = 0\n    al = 0\n    ar = 0\n    ans = 0\n    now = 0\n    for i in range(n):\n        vis[num[i]] += 1\n        if vis[num[i]] == 1:\n            now += 1\n        while now > m:\n            vis[num[l]] -= 1\n            if vis[num[l]] == 0:\n                now -= 1\n            l += 1\n        if i - l + 1 > ar - al + 1:\n            ar = i\n            al = l\n    print('{0} {1}'.format(al+1, ar+1))\n\n\n\n\n\n"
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
