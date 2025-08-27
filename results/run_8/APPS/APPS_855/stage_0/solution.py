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
        _SRC = "\nk,a0,b0 = map(int,input().split())\na0,b0 = a0-1,b0-1\n\nA = tuple(tuple(map(lambda c: int(c)-1,input().split())) for _ in range(3))\nB = tuple(tuple(map(lambda c: int(c)-1,input().split())) for _ in range(3))\n\n# A chose i and B chose j implies ? will choose ?[i][j]\n\nscore = lambda a,b: (int((a-b)%3==1),int((b-a)%3==1))\n\nS = set()\n\ncur = (a0,b0)\n\nwhile cur not in S:\n  S.add(cur)\n  a,b = cur\n  cur = (A[a][b],B[a][b])\n\npre = (0,0)\np = (a0,b0)\nwhile k > 0 and p != cur:\n  pre = tuple(c+d for c,d in zip(pre,score(*p)))\n  a,b = p\n  p = (A[a][b],B[a][b])\n  k -= 1\n\nif k == 0:\n  print(*pre)\n  return\n\n# cycle length\nL = 1\ncnt = score(*cur)\na,b = cur\np = (A[a][b],B[a][b])\n\nwhile p != cur:\n  cnt = tuple(c+d for c,d in zip(cnt,score(*p)))\n  L += 1\n  a,b = p\n  p = (A[a][b],B[a][b])\n\nn = k//L\nk -= (k//L)*L\ncnt = (cnt[0]*n,cnt[1]*n)\n\nsuf = (0,0)\np = cur\nwhile k > 0:\n  suf = tuple(c+d for c,d in zip(suf,score(*p)))\n  a,b = p\n  p = (A[a][b],B[a][b])\n  k -= 1\n\nprint(*(a+b+c for a,b,c in zip(pre,cnt,suf)))"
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
