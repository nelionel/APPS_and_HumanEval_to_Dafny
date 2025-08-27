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
        _SRC = "#! usr/bin/env python\n# -*- coding: utf-8 -*-\n\nfrom collections import deque\nimport heapq\nimport math\nimport bisect\n\n\ndef main():\n    N, M, K = list(map(int, input().split()))\n    A = list(map(int, input().split()))\n\n    B = [(A[i], i) for i in range(N)]\n    B.sort(reverse=True)\n\n    used = [0] * N\n    ans = 0\n    for i in range(M*K):\n        idx = B[i][1]\n        used[idx] = 1\n        ans += B[i][0]\n\n    lst = []\n    cnt = le = 0\n    for i in range(N):\n        if used[i]:\n            cnt += 1\n        if cnt == M:\n            lst.append(i+1)\n            cnt = 0\n            le += 1\n            if le == K - 1:\n                break\n\n    print(ans)\n    print(*lst)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
