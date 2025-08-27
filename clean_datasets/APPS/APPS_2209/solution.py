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
        _SRC = "import functools\n\nn = int(input())\n\narr = [input() for i in range(n)]\n\ndef compare(s1, s2):\n    a = s1.count('s')\n    b = s2.count('s')\n\n    if (a*len(s2)) < b*len(s1):\n        return 1\n    return -1\n\narr = sorted(arr, key=functools.cmp_to_key(compare))\n\ns = ''.join(arr)\nc = 0\nt = 0\n\nfor char in s:\n    if char == 's':\n        c += 1\n    elif char == 'h':\n        t += c\nprint(t)\n\n"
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
