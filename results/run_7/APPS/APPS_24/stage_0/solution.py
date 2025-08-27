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
        _SRC = "s = [ [ c for c in input() ] for i in range(10) ]\ndef win():\n  for i in range(10):\n    for j in range(10):\n      ok = True\n      for k in range(5):\n        if j+k>9: ok = False\n        elif s[i][j+k] != 'X': ok = False\n      if ok: return True\n      ok = True\n      for k in range(5):\n        if i+k>9: ok = False\n        elif s[i+k][j] != 'X': ok = False\n      if ok: return True\n      ok = True\n      for k in range(5):\n        if j+k>9 or i+k>9: ok = False\n        elif s[i+k][j+k] != 'X': ok = False\n      if ok: return True\n      ok = True\n      for k in range(5):\n        if i-k<0 or j+k>9: ok = False\n        elif s[i-k][j+k] != 'X': ok = False\n      if ok: return True\n  return False\nfor i in range(10):\n  for j in range(10):\n    if s[i][j]=='.':\n      s[i][j] = 'X'\n      if win():\n        print('YES')\n        return\n      s[i][j] = '.'\nprint('NO')\n"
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
