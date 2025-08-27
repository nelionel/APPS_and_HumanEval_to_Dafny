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
        _SRC = "import sys\nreadline = sys.stdin.readline\ndef ceil(a, b):\n    return -(-a//b)\n\ndef main():\n    N = int(readline())\n    inp = [tuple(map(int, readline().rstrip().split())) for _ in range(N)]\n    scr_t, scr_a = 0, 0\n    for t, a in inp:\n        if t >= scr_t and a >= scr_a:\n            scr_t = t\n            scr_a = a\n        elif t < scr_t and a >= scr_a:\n            scr_t = t * ceil(scr_t, t)\n            scr_a = scr_t * a // t\n        elif a < scr_a and t >= scr_t:\n            scr_a = a * ceil(scr_a, a)\n            scr_t = scr_a * t // a\n        else:\n            if t / a >= scr_t / scr_a:\n                scr_a = a * ceil(scr_a, a)\n                scr_t = scr_a * t // a\n            else:\n                scr_t = t * ceil(scr_t, t)\n                scr_a = scr_t * a // t\n\n    print((scr_t + scr_a))\n\ndef __starting_point():\n    main()\n\n__starting_point()"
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
