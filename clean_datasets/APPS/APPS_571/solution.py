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
        _SRC = "n = q = int(input())\nk = list(input())\ncntl = k.count('(')\ncntr = k.count(')')\ncntq = k.count('?')\nfor i in range(n):\n    if k[i] == '?':\n        if cntl < q // 2 and cntr + cntq >= q // 2:\n            k[i] = '('\n            cntl += 1\n            cntq -= 1\n        else:\n            k[i] = ')'\n            cntr += 1\n            cntq -= 1\n        \ndef check():\n    cnt = 0\n    m = 0\n    for i in k:\n        m += 1\n        if i == '(':\n            cnt += 1\n        else:\n            cnt -= 1\n        if cnt == 0 and m < n or cnt < 0:\n            return False\n    return cnt == 0\n\nprint(''.join(k) if check() else ':(')\n            \n            \n"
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
