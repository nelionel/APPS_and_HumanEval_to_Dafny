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
        _SRC = "import sys\nfrom collections import Counter\nreadline = sys.stdin.readline\n\nN = int(readline())\nA = list(map(int, readline().split()))\n\nS = set()\n\nans = True\nAns = [] \ncnt = 0\nfor a in A:\n    cnt += 1\n    if a > 0:\n        S.add(a)\n    else:\n        a = -a\n        if a not in S:\n            ans = False\n            break\n        S.remove(a)\n    if not S:\n        Ans.append(cnt)\n        cnt = 0\n\nif cnt:\n    ans = False\n\nif ans:\n    A.reverse()\n    for c in Ans:\n        CA = Counter()\n        for _ in range(c):\n            CA[abs(A.pop())] += 1\n        if any(v > 2 for v in CA.values()):\n            ans = False\n            break\n\nif ans:\n    print(len(Ans))\n    print(*Ans)\nelse:\n    print(-1)"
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
