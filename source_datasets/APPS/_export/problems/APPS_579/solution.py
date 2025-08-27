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
        _SRC = "import numpy as np\n\n\ndef main():\n    n, k = list(map(int, input().split()))\n    p = [int(i) - 1 for i in input().split()]\n    c = [int(i) for i in input().split()]\n\n    seen = set()\n    loop_list = []\n    for start in range(n):\n        v = start\n        loop = []\n        while v not in seen:\n            seen.add(v)\n            loop.append(c[v])\n            v = p[v]\n        seen.add(v)\n        if loop:\n            loop_list.append(np.array(loop))\n\n    ans = min(c)\n    for loop in loop_list:\n        loop_len = len(loop)\n        loop_num = k // loop_len\n        loop_mod = k % loop_len\n        loop_sum = sum(loop)\n        table = np.zeros((loop_len, loop_len), dtype=int)\n        table[0] = loop.cumsum()\n        table[:, -1] = loop_sum\n        for i in range(loop_len - 1):\n            table[i + 1, :-1] = (table[i] - loop[i])[1:]\n        ans = max(table[:, :min(loop_len, k)].max(), ans)\n        if loop_num > 0:\n            ans = max(loop_sum * (loop_num - 1) + table[:, :loop_len].max(), ans)\n            if loop_mod > 0:\n                ans = max(loop_sum * loop_num + table[:, :loop_mod].max(), ans)\n    print(ans)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
