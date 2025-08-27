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
        _SRC = "import sys\nreadline = sys.stdin.readline\n\nH, W = map(int, readline().split())\nG = [[1 if s == '#' else 0 for s in readline().strip()] for _ in range(H)]\n\nDIREC = [(0, 1), (1, 0), (-1, 0), (0, -1)]\ndef calc():\n    zh = 0      \n    for i in range(H):\n        cnt = 0\n        for j in range(W):\n            if G[i][j]:\n                if cnt == 0:\n                    cnt = 1\n                    continue\n                if cnt == 1:\n                    continue\n                if cnt == 2:\n                    return -1\n            else:\n                if cnt == 0:\n                    continue\n                cnt = 2\n        if cnt == 0:\n            zh = 1\n    zw = 0\n    for j in range(W):\n        cnt = 0\n        for i in range(H):\n            if G[i][j]:\n                if cnt == 0:\n                    cnt = 1\n                    continue\n                if cnt == 1:\n                    continue\n                if cnt == 2:\n                    return -1\n            else:\n                if cnt == 0:\n                    continue\n                cnt = 2\n        if cnt == 0:\n            zw = 1\n    if zw^zh:\n        return -1\n    ans = 0\n    used = set()\n    geta = W\n    for i in range(H):\n        for j in range(W):\n            if G[i][j] == 0:\n                continue\n            if (i*geta + j) in used:\n                continue\n            ans += 1\n            stack = [i*geta + j]\n            while stack:\n                nh, nw = divmod(stack.pop(), geta)\n                for dh, dw in DIREC:\n                    fh, fw = nh+dh, nw+dw\n                    if not 0 <= fh < H or not 0 <= fw < W:\n                        continue\n                    if not G[fh][fw]:\n                        continue\n                    vf = fh*geta + fw\n                    if vf in used:\n                        continue\n                    stack.append(vf)\n                    used.add(vf)\n    return ans\nprint(calc())"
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
