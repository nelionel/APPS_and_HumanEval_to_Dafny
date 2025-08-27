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
        _SRC = "n=int(input())\ndict1={}\ndict2={}\nfor i in range(n):\n    s=input()\n    s=s.split('/')\n    c=int(s[1])\n    s=s[0].strip('(').strip(')').split('+')\n    a=int(s[0])\n    b=int(s[1])\n    ans=(a+b)/c\n    try:\n        dict2[ans] += 1\n    except:\n        dict2[ans] = 1\n    dict1[i] = ans\nfor i in range(n):\n    print(dict2[dict1[i]],end=' ')\n"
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
