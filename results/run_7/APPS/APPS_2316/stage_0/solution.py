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
        _SRC = "import sys\ninput = sys.stdin.readline\ndef main():\n    t = int(input())\n    \n    for _ in range(1, t+1):\n    \n        x, n, m = map(int, input().split())\n        while(n):\n            if(x <= (x>>1) + 10):\n                break\n            x = (x>>1) + 10\n            n -= 1\n        x -= m * 10\n        if(x > 0):\n            print(\"NO\")\n        else:\n            print(\"YES\")\n        \n        \n        \nmain()"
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
