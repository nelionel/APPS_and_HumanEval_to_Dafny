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
        _SRC = "import sys\nreadline = sys.stdin.readline\nN, M = map(int, readline().split())\n\nEdge = [[] for _ in range(N)]\n\nfor _ in range(M):\n    a, b = map(int, readline().split())\n    a -= 1\n    b -= 1\n    Edge[a].append(b)\n    Edge[b].append(a)\n\nused = set()\nans = 0\nmp = -1\nfor i in range(N):\n    if i in used:\n        continue\n    if mp >= i:\n        ans += 1\n        Edge[mp].append(i)\n        Edge[i].append(mp)\n        mp = max(mp, i)\n    else:\n        st = i\n    \n    stack = [i]\n    while stack:\n        vn = stack.pop()\n        for vf in Edge[vn]:\n            if vf not in used:\n                mp = max(mp, vf)\n                used.add(vf)\n                stack.append(vf)\n\nprint(ans)"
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
