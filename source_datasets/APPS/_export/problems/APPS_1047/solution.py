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
        _SRC = "import sys\n\ndef get_max_kvazi(n):\n    s = str(n)\n    ans = ''\n    for c in s:\n        if c == '0':\n            ans = ans + '0'\n        else:\n            ans = ans + '1'\n    return int(ans)\n\nfin = sys.stdin\nfout = sys.stdout\n\n#fin = open(\"input.txt\", 'r')\n#fout = open(\"output.txt\", 'w')\n\nn = int(fin.readline())\nans = []\nwhile (n > 0):\n    cur = get_max_kvazi(n)\n    ans.append(cur)\n    n -= cur\nprint(len(ans))\nprint(*ans)\n"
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
