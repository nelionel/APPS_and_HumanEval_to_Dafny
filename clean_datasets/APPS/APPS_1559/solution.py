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
        _SRC = "l = int(input())\na = input()\nla = len(a)\nif la % l != 0:\n    per = la//l+1\n    ans = '1'+'0'*(l-1)\n    ans *= per\n    print(ans)\nelse:\n    ans = a[:l]\n    per = la//l\n    if ans*per > a:print(ans*per)\n    else:\n        temp = str(int(ans)+1)\n        if len(temp) == l:print(temp*per)\n        else:\n            temp = '1'+'0'*(l-1)\n            temp *= (per+1)\n            print(temp)\n"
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
