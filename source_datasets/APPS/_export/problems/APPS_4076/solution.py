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
        _SRC = "import math\nA,B,H,M = map(int,input().split())\nif H >= 12:\n    H -= 12\nchoperminute = 360/60 ##\u4e00\u5206\u3067\u9577\u91dd\u304c\u4f55\u5ea6\u52d5\u304f\u304b\ntanperminute = 30/60 ##\u4e00\u5206\u3067\u77ed\u91dd\u304c\u4f55\u5ea6\u52d5\u304f\u304b\n\ntankaku = H*30 + tanperminute*M\nchokaku = choperminute*M\n\nif chokaku >= tankaku:\n    angle = chokaku -tankaku\nelse:\n    angle = tankaku - chokaku\n    \nif angle > 180:\n    angle = 360 -angle\n    \nansjyou = (A**2) + (B**2) - (2*A*B*math.cos(math.radians(angle)))\nprint(ansjyou**0.5)"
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
