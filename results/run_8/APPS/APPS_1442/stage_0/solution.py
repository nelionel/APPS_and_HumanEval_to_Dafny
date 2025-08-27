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
        _SRC = "#!/usr/bin/env python3\nimport collections\n\nn, s = list(map(int, input().split()))\n\nbuy_orders = collections.defaultdict(int)\nsell_orders = collections.defaultdict(int)\n\nfor i in range(n):\n    d, p, q = input().split()\n    p, q = int(p), int(q)\n\n    if d == 'B':\n        buy_orders[p] += q\n    else:\n        sell_orders[p] += q\n\nbuy_orders = sorted(list(buy_orders.items()), reverse=True)\nsell_orders = sorted(list(sell_orders.items()), reverse=True)\n\nfor order in sell_orders[-s:]:\n    print('S', order[0], order[1])\nfor order in buy_orders[:s]:\n    print('B', order[0], order[1])\n"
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
