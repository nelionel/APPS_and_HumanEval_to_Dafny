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
        _SRC = "def sum_zeroth(arr):\n    res = 0\n    for elem in arr:\n        res += elem[0]\n    return res\n\nn, a, b, k = list(map(int, input().split()))\ndata = input()\ndist = []\npp = 0\n\nlast = 0\nfor i in range(n):\n    if data[i] == '1':\n        dist.append((last, i))\n        pp += (i - last) // b\n        last = i + 1\n\ndist.append((last, n))\npp += (n - last) // b\npos = []\nminp = pp - a + 1\nfnd = False\n\nfor elem in dist:\n    cur = elem[0] - 1\n    while (cur + b) < elem[1]:\n        cur += b\n        pos.append(cur + 1)\n        if len(pos) == minp:\n            fnd = True\n            break\n    if fnd:\n        break\n\nprint(minp)\nprint(' '.join(map(str, pos)))\n"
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
