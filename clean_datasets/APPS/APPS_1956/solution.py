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
        _SRC = "\n\ndef f(s,e):\n\tif e%2:\n\t\treturn 1-s%2\n\telif s*2>e:\n\t\treturn s%2\n\telse:\n\t\treturn g(s,e//2)\ndef g(s,e):\n\tif 2*s>e:\n\t\treturn 1\n\telse:\n\t\treturn f(s,e//2)\n\na=[tuple(map(int,input().split())) for i in range(int(input()))]\nb=1\nfor i in a:\n\tb1=g(*i)|(f(*i)<<1)\n\tb=b1^3 if b==2 else b1\n\tif b==0:\n\t\tprint('0 0')\n\t\treturn\n\telif b==3:\n\t\tprint('1 1')\n\t\treturn\n\t\t\nif b==2:\n\tprint('1 0')\nelse:\n\tprint('0 1')\n\t\n"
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
