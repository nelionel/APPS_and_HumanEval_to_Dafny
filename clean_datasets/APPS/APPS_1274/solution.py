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
        _SRC = "import sys, math\nfrom functools import lru_cache\nimport numpy as np\nimport heapq\nfrom collections import defaultdict\nsys.setrecursionlimit(10**9)\nMOD = 10**9+7\n\ndef input():\n    return sys.stdin.readline()[:-1]\n\ndef mi():\n    return list(map(int, input().split()))\n\ndef ii():\n    return int(input())\n\ndef i2(n):\n    tmp = [list(mi()) for i in range(n)]\n    return [list(i) for i in zip(*tmp)]\n\n\ndef lcm(a, b):\n    return a*b//math.gcd(a, b)\n\n\ndef main():\n    N, M = mi()\n    A, B = i2(N)\n    ans = 0\n\n    d = defaultdict(list)\n    for i in range(N):\n        d[A[i]].append(B[i])\n\n    h = []\n    heapq.heapify(h)\n\n    for i in range(1, M+1):\n        for v in d[i]:\n            heapq.heappush(h, -v)\n        if h:\n            ans -= heapq.heappop(h)\n        else:\n            continue\n\n    print(ans)\n\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
