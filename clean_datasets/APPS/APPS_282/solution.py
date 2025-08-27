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
        _SRC = "'''input\n4 2\n1001\n'''\n\ndef list_input():\n    return list(map(int,input().split()))\ndef map_input():\n    return map(int,input().split())\ndef map_string():\n    return input().split()\n    \nn,d = map_input()\ns = input()\ncur = 0\ncnt = 0\nwhile cur < n-1:\n\tj = -1\n\tfor i in range(cur+1,min(cur+d+1,n)):\n\t\tif s[i] == '1': j = i\n\tif j == -1:\n\t\tprint(-1)\n\t\tbreak\n\tcur = j\n\tcnt += 1\nelse: print(cnt)\t\t\t"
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
