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
        _SRC = "def XorWorld():\n    a, b = list(map(int, input().split()))\n    if a%2 == 0 and b%2 == 0:\n        if ((b-a)//2)%2 == 0:\n            print((0^b))\n        else:\n            print((1^b))\n    elif a%2 == 0:\n        if ((b-a+1)//2)%2 == 0:\n            print((0))\n        else:\n            print((1))\n    elif b%2 == 0:\n        if ((b-a-1)//2)%2 == 0:\n            print((0^a^b))\n        else:\n            print((1^a^b))\n    else:\n        if ((b-a)//2)%2 == 0:\n            print((0^a))\n        else:\n            print((1^a))\n\ndef __starting_point():\n    XorWorld()\n    \n\n__starting_point()"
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
