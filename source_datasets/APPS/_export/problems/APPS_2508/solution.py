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
        _SRC = "from collections import deque\nimport sys\n\nN_MAX = 200000 + 5\n\nH, W, K = list(map(int, input().split()))\nsth, stw, glh, glw = list(map(int, input().split()))\n\nINF = 10**6 * K\n\ndp = [[INF for _ in range(W+2)] for _ in range(H+2)]\n\ndp[0] = [-1]*(W+2)\ndp[H+1] = [-1]*(W+2)\nfor h in range(1, H+1):\n    s = sys.stdin.readline()\n    dp[h][0] = -1\n    dp[h][W+1] = -1\n    for w in range(1, W+1):\n        if s[w-1] == \"@\":\n            dp[h][w] = -1\n\n\n# Seen = [[INF]*W for _ in range(H)]\nXY = {(1, 0), (-1, 0), (0, 1), (0, -1)}\n\n\ndef bfs(sth, stw, glh, glw):\n    next_q = deque()\n    next_q.append((sth, stw, 0))\n    dp[sth][stw] = 0\n\n    while len(next_q) != 0:\n        # \u30ad\u30e5\u30fc\u53d6\u308a\u51fa\u3057(\u5148\u982d)\n        h, w, c = next_q.popleft()\n        for dh, dw in XY:\n            for sk in range(1, K+1):\n                hs, ws = h + dh*sk, w + dw*sk\n                if dp[hs][ws] == -1:\n                    break\n                if dp[hs][ws] == INF:\n                    next_q.append((hs, ws, c+1))\n                    dp[hs][ws] = c + 1\n                elif dp[hs][ws] <= c:\n                    break\n                if hs == glh and ws == glw:\n                    return c + 1\n    return -1\n\n\ndef main():\n    ret = bfs(sth, stw, glh, glw)\n    print(ret)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
