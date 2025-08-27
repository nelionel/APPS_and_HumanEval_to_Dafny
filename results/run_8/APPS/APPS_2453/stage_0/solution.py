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
        _SRC = "3\n\ndef solve(N, A):\n    cnt = [0] * (N + 1)\n\n    evd = {}\n    xs = []\n    for a, b in A:\n        if a not in evd:\n            evd[a] = [0, 0]\n            xs.append(a)\n        if b not in evd:\n            evd[b] = [0, 0]\n            xs.append(b)\n\n        evd[a][0] += 1\n        evd[b][1] += 1\n\n    xs.sort()\n\n    px = xs[0] - 1\n    pop = 0\n    for x in xs:\n        cnt[pop] += x - px - 1\n        cnt[pop + evd[x][0]] += 1\n        pop -= evd[x][1]\n        pop += evd[x][0]\n        px = x\n\n    return cnt[1:]\n\n\ndef main():\n    N = int(input())\n    A = [tuple([int(e) for e in input().split(' ')]) for _ in range(N)]\n    print(*solve(N, A))\n\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
