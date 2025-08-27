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
        _SRC = "import sys\nimport heapq\ninput = sys.stdin.readline\n\n\ndef main():\n    N = int(input())\n    S = [[x for x in input().split()] for _ in range(2 * N)]\n\n    q = []\n    ans = []\n    for s in S[::-1]:\n        if s[0] == \"-\":\n            heapq.heappush(q, int(s[1]))\n        else:\n            if q:\n                c = heapq.heappop(q)\n                ans.append(c)\n            else:\n                print(\"NO\")\n                return\n\n    ans2 = ans[::-1]\n\n    q = []\n    current = 0\n    for s in S:\n        if s[0] == \"-\":\n            c = heapq.heappop(q)\n            if c != int(s[1]):\n                print(\"NO\")\n                return\n        else:\n            heapq.heappush(q, ans2[current])\n            current += 1\n\n    print(\"YES\")\n    print(*ans2)\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
