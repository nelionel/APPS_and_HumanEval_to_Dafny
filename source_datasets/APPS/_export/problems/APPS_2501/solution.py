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
        _SRC = "from collections import defaultdict\n\ndef main():\n    d = defaultdict(int)\n    d2 = defaultdict(int)\n\n    N = int(input())\n    A = list(map(int, input().split()))\n\n    for i in range(N):\n        d[i + 1 + A[i]] += 1\n        d2[max(0, (i + 1) - A[i])] += 1\n\n    ans = 0\n\n    for k,v in d.items():\n        if k == 0:continue\n        ans += v * d2[k]\n\n    print(ans)\n\ndef __starting_point():\n    main()\n__starting_point()"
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
