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
        _SRC = "import sys\n\ns = input()\nqc = s.count('Q')\nqs = int(qc ** 0.5)\nhc = s.count('H')\nif qs == 0:\n    print('Yes')\n    return\nif not qc == qs ** 2:\n    print('No')\n    return\nif not hc % (qs + 1) == 0:\n    print('No')\n    return\n\nt = s.split('Q')\npre = len(t[0]) // 2\nsuf = 0 if len(t) == 1 else len(t[-1]) // 2\na = ['H' * pre] + t[1 : qs] + ['H' * suf]\no = [c for c in 'Q'.join(a)]\ng = []\nfor c in o:\n    if c == 'H':\n        g += ['H']\n    else:\n        g += o\n\nprint('Yes' if ''.join(g) == s else 'No')\n"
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
