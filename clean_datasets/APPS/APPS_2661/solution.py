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
        _SRC = "import sys\ninput = sys.stdin.readline\nsys.setrecursionlimit(10**8)\nmod = 10**9+7\n\ndef main():\n    n = int(input())\n    ans = [[0 for _ in range(n)] for _ in range(n)]\n    s = list(map(int, input().split()))\n    t = list(map(int, input().split()))\n    u = list(map(int, input().split()))\n    v = list(map(int, input().split()))\n    for i in range(n):\n        if not s[i]:\n            for j in range(n):\n                ans[i][j] = ans[i][j]|u[i]\n        if not t[i]:   \n            for j in range(n):\n                ans[j][i] = ans[j][i]|v[i]\n    for i in range(n):\n        for j in range(n):\n            if (u[i] & v[j]):\n                ans[i][j] = ans[i][j]|(u[i]&v[j])\n    for x in range(n):\n        if not s[x]:\n            continue\n        x_sum = ans[x][0]\n        for y in range(n):\n            x_sum = x_sum|ans[x][y]\n        if x_sum == u[x]: \n            continue\n        up = u[x] - x_sum\n        for y in range(n):\n            if t[y]:\n                continue\n            y_mul = ans[0][y]\n            for i in range(n):\n                if i == x:\n                    continue\n                y_mul = y_mul&ans[i][y]\n            up_y = (~y_mul)&up\n            ans[x][y] += up_y\n            up -= up_y\n            if not up:\n                break\n    for y in range(n):\n        if not t[y]:\n            continue\n        y_sum = ans[0][y]\n        for x in range(n):\n            y_sum = y_sum|ans[x][y]\n        if y_sum == v[y]: \n            continue\n        up = v[y] - y_sum\n        for x in range(n):\n            if s[x]:\n                continue\n            x_mul = ans[x][0]\n            for j in range(n):\n                if y == j:\n                    continue\n                x_mul = x_mul&ans[x][j]\n            up_x = (~x_mul)&up\n            ans[x][y] += up_x\n            up -= up_x\n            if not up:\n                break\n    for i in range(n):\n        check_xs = ans[i][0]\n        check_ys = ans[0][i]\n        check_xm = ans[i][0]\n        check_ym = ans[0][i]\n        for j in range(n):\n            check_xs = check_xs|ans[i][j]\n            check_ys = check_ys|ans[j][i]\n            check_xm = check_xm&ans[i][j]\n            check_ym = check_ym&ans[j][i]\n        if s[i] and u[i] != check_xs:\n            print(-1)\n            return       \n        if t[i] and v[i] != check_ys:\n            print(-1)\n            return       \n        if not s[i] and u[i] != check_xm:\n            print(-1)\n            return       \n        if not t[i] and v[i] != check_ym:\n            print(-1)\n            return\n    for i in range(n):\n        print(*ans[i])\n\ndef __starting_point():\n    main()\n__starting_point()"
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
