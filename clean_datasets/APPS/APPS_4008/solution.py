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
        _SRC = "def main():\n    n, k = list(map(int, input().split()))\n    a = list(map(int, input().split()))\n    colors = [[] for _ in range(k)]\n    seen = [0 for _ in range(5003)]\n    ans = [-1 for _ in range(n)]\n    for i, x in enumerate(a):\n        if seen[x] >= k:\n            print('NO')\n            return\n        ans[i] = seen[x]\n        colors[ans[i]].append(i)\n        seen[x] += 1\n\n    p = 0\n    for i in range(k):\n        if not colors[i]:\n            while p < i and len(colors[p]) == 1:\n                p += 1\n            if p == i:\n                print('NO')\n                return\n\n            colors[i].append(colors[p].pop())\n            ans[colors[i][-1]] = i\n\n    print('YES')\n    print(' '.join(str(x + 1) for x in ans))\n\nmain()\n"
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
