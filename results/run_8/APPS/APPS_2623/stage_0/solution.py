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
        _SRC = "import sys\nreadline = sys.stdin.readline\n\nT = int(readline())\nAns = [None]*T\nfor qu in range(T):\n    N, K = map(int, readline().split())\n    S = list(map(lambda x: ord(x)-97, readline().strip()))\n    S.sort()\n    if len(set(S[:K])) != 1:\n        Ans[qu] = chr(97+S[K-1])\n        continue\n    L = len(set(S[K:]))\n    if L == 1:\n        res = [S[0]] + [S[K]]*(-((K-N)//K))\n    else:\n        res = [S[0]] + S[K:]\n    Ans[qu] = ''.join(map(lambda x: chr(x+97), res))\n            \nprint('\\n'.join(map(str, Ans)))"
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
