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
        _SRC = "s = input().strip()\nif len(s)<=2:\n    print(s)\n    return\nne = s[0]+s[1]\nfor i in range(2,len(s)):\n    if s[i]!=s[i-1] or s[i]!=s[i-2]:\n        ne+=s[i]\nne2 = ne[:3]\nfor i in range(3,len(ne),1):\n    if ne2[-3]==ne2[-2] and ne2[-1]==ne[i]:\n        pass\n    else:\n        ne2+=ne[i]\nprint(ne2)"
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
