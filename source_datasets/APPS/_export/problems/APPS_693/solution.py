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
        _SRC = "from collections import defaultdict\n\n\nn, m = list(map(int, input().split()))\n\nns = list(map(int, input().split()))\nms = list(map(int, input().split()))\nsumms = sum(ms)\n\ntarget = {\n    i: m\n    for i, m in enumerate(ms, 1)\n}\nremain = set(i for i, m in list(target.items()) if m != 0)\n\ncount = defaultdict(int)\n\na = 0\nb = 0\n\nwhile remain and b < n:\n    count[ns[b]] += 1\n    if ns[b] in remain and target[ns[b]] <= count[ns[b]]:\n        remain.remove(ns[b])\n    b += 1\n\nif remain:\n    print(-1)\nelse:\n    ans = b - summs\n    while b <= n:\n        if remain:\n            if b >= n:\n                break\n            count[ns[b]] += 1\n            if ns[b] in remain and target[ns[b]] <= count[ns[b]]:\n                remain.remove(ns[b])\n            b += 1\n        else:\n            count[ns[a]] -= 1\n            if target[ns[a]] > count[ns[a]]:\n                remain.add(ns[a])\n            else:\n                ans = min(ans, b - a - 1 - summs)\n            a += 1\n\n    print(ans)\n"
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
