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
        _SRC = "# -*- coding:utf-8 -*-\n\n\"\"\"\n\ncreated by shuangquan.huang at 11/20/18\n\n\"\"\"\nimport collections\nimport bisect\n\nN, M = map(int, input().split())\nvlines = []\nfor i in range(N):\n    x = int(input())\n    vlines.append(x)\n\nvlines.sort()\nvlines.append(10**9)\n\nyxs = collections.defaultdict(list)\nys = set()\nfor i in range(M):\n    l, r, y = map(int, input().split())\n    yxs[y].append((l, r))\n    if l <= 1:\n        ys.add(y)\n\n\ndef merge(segs):\n    segs.sort()\n    ans = [segs[0]]\n    for s in segs[1:]:\n        pre = ans[-1]\n        if s[0] > pre[1]:\n            # ans.append(s)\n            return ans[0]\n        else:\n            ans[-1] = (pre[0], s[1])\n    \n    return ans[0]\n\n\nxs = [merge(yxs[y])[1] for y in ys]\nxs.sort()\n\nans = float('inf')\nfor i, x in enumerate(vlines):\n    if i >= ans:\n        break\n    # count = i + sum([1 if u >= x else 0 for u in xs])\n    count = i + len(xs) - bisect.bisect_left(xs, x)\n    ans = min(ans, count)\n\nprint(ans)"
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
