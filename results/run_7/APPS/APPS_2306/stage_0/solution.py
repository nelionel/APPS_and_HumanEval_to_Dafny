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
        _SRC = "import sys\ninput = sys.stdin.readline\n\ndef main():\n    N = int(input())\n    t = list(map(lambda x: int(x) * 2, input().split()))\n    v = list(map(float, input().split())) + [0]\n\n    for i in range(1, N):\n        t[i] += t[i-1]\n    t += [t[-1]]\n    vnow = [0.0] * (t[-1] + 1)\n    vr = [0.0] * (t[-1] + 1)\n    r = 0\n    for i in range(1, len(vr)):\n        if i < t[r]:\n            vr[i] = v[r]\n        elif i == t[r]:\n            vr[i] = min(v[r], v[r+1])\n            r += 1\n        vnow[i] = min(vnow[i-1] + 0.5, vr[i])\n    for i in range(len(vr)-2, -1, -1):\n        vnow[i] = min(vnow[i], vnow[i+1] + 0.5)\n    \n    print(sum(vnow) / 2)\n\ndef __starting_point():\n    main()\n__starting_point()"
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
