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
        _SRC = "def list_input():\n    return list(map(int,input().split()))\ndef map_input():\n    return map(int,input().split())\ndef map_string():\n    return input().split()\n    \na,b,f,k = map_input()\ntot = a*k\ns = 2*a-f\ncur = 0\ncnt = b\ngo = 0\nans = 0\nwhile cur < tot:\n\tgo = 1-go\n\tif(go == 1):\n\t\tif cnt < s and cnt < tot-cur:\n\t\t\tif(cnt < f):\n\t\t\t\tprint(-1)\n\t\t\t\tbreak\n\t\t\tcnt = b\n\t\t\tans += 1\n\t\t\tcnt -= (a-f)\n\t\telse: cnt -= a\t\n\telse:\n\t\tif cnt < a+f and cnt < tot-cur:\n\t\t\tif(cnt < a-f):\n\t\t\t\tprint(-1)\n\t\t\t\tbreak\n\t\t\tcnt = b\n\t\t\tans += 1\n\t\t\tcnt -= (f)\n\t\telse:cnt -= a\t\n\tcur += a\n\t# print(cur,cnt,ans)\t\n\tif(cnt < 0):\n\t\tprint(-1)\n\t\tbreak\nelse:\n\tprint(ans)"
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
