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
        _SRC = "S = input()\nS = \"\".join(list(reversed(S)))\nstr_list = [\"dream\", \"dreamer\", \"erase\", \"eraser\"]\nrev_str = []\nfor i in str_list:\n    rev_str.append(\"\".join(list(reversed(i))))\nis_OK = True\nwhile len(S) > 0:\n    if S[0:5] in rev_str:\n        S = S[5:]\n    elif S[0:6] in rev_str:\n        S = S[6:]\n    elif S[0:7] in rev_str:\n        S = S[7:]\n    else:\n        is_OK = False\n        break\nif is_OK:\n    print(\"YES\")\nelse:\n    print(\"NO\")\n"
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
