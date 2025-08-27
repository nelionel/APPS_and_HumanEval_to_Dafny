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
        _SRC = "t = int(input())\n\nfor _ in range(t):\n    n, k = [int(x) for x in input().split()]\n    l1, r1 = [int(x) for x in input().split()]\n    l2, r2 = [int(x) for x in input().split()]\n    if l1 > l2:\n        l1, r1, l2, r2 = l2, r2, l1, r1\n\n    if l2 < r1:\n        # they already intersect.\n        start = (min(r1, r2) - max(l1, l2))*n\n        if start >= k:\n            print(0)\n            continue\n        cheap = n*(max(r1, r2) - min(l1, l2)) - start\n        if start + cheap >= k:\n            print(k - start)\n            continue\n        else:\n            print(cheap + (k - start - cheap)*2)\n            continue\n\n    # they do not intersect yet.\n    best = 10**100\n    cost_sf = 0\n    intersection_sf = 0\n    for j in range(n):\n        # compute price using j-th interval as the last.\n        cost_sf += l2 - r1\n        cheap = r2 - l1\n        if intersection_sf + cheap >= k:\n            best = min(best, cost_sf + max((k - intersection_sf), 0))\n\n        intersection_sf += cheap\n        cost_sf += cheap\n        \n        best = min(best, cost_sf + max((k - intersection_sf)*2, 0))\n    print(best)\n\n"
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
