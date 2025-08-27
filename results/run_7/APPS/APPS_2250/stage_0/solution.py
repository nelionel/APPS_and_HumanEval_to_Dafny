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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nt = int(input())\nfor _ in range(t):\n    n = int(input())\n    s = input().strip()\n\n    lengths = []\n    curr = s[0]\n    currLen = 0\n    for c in s:\n        if c == curr:\n            currLen += 1\n        else:\n            lengths.append(currLen)\n            currLen = 1\n            curr = c\n    if currLen < n and s[0] == s[-1]:\n        lengths[0] += currLen\n    else:\n        lengths.append(currLen)\n\n\n    out = 0\n    if len(lengths) == 1 and n >= 3:\n        out = 1\n        lengths[0] -= 1\n        lengths.append(1)\n        \n\n    for v in lengths:\n        out += v // 3\n    print(out)\n    \n"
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
