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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nN, K = list(map(int, input().split()))\nnums = []\nfor i in range(N):\n    t, d = list(map(int, input().split()))\n    nums.append((d, t))\nnums.sort(reverse=True)\nse = set()\na1 = []\na2 = []\nrest = []\nfor i, n in enumerate(nums):\n    if i < K:\n        if not n[1] in se:\n            se.add(n[1])\n            a1.append(n)\n        else:\n            a2.append(n)\n    else:\n        rest.append(n)\npoints = 0\nfor (d, t) in a1: points += d\nfor (d, t) in a2: points += d\nans = points + pow(len(se), 2)\na2.sort()\nidx2 = 0\nfor i, (d, t) in enumerate(rest):\n    if t in se: continue\n    if len(a2) <= idx2: break\n    points -= a2[idx2][0]\n    idx2 += 1\n    points += d\n    se.add(t)\n    ans = max(ans, points+pow(len(se), 2))\nprint(ans)\n"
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
