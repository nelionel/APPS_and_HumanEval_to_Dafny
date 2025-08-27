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
        _SRC = "ans = 1000000000\nn, k = [int(i) for i in input().split()]\ns = input()\nl = len(s)\nd = [k // 2, (k + 1) // 2]\nnearl = [0] * n\nnearr = [0] * n\nlast = 1000000000\nfor i in range(n):\n    if s[i] == '0':\n        last = i\n    nearl[i] = last\nfor i in range(n - 1, -1, -1):\n    if s[i] == '0':\n        last = i\n    nearr[i] = last\nfor i in d:\n    itl = 0\n    nf = 0\n    itr = 0\n    while s[itl] == '1':\n        itl += 1\n    cnt = 0\n    nf = itl\n    while cnt < i:\n        cnt += 1\n        nf += 1\n        while s[nf] == '1':\n            nf += 1\n    cnt = 0\n    itr = nf\n    while cnt < k - i:\n        cnt += 1\n        itr += 1\n        while s[itr] == '1':\n            itr += 1\n    while True:\n        pos = (itr + itl) // 2\n        pos1 = nearl[pos]\n        ans = min(ans, max(pos1 - itl, itr - pos1))\n        pos1 = nearr[pos]\n        ans = min(ans, max(pos1 - itl, itr - pos1))\n        itr += 1\n        while itr < l and s[itr] == '1':\n            itr += 1\n        if itr == l:\n            break\n        itl += 1\n        while s[itl] == '1':\n            itl += 1\nprint(ans)"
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
