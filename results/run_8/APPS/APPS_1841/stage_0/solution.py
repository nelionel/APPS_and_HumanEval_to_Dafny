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
        _SRC = "import sys\nn,m=list(map(int,sys.stdin.readline().split()))\n\nA=list(map(int,sys.stdin.readline().split()))\n\nAns=[1]\n\nE={}\nE[A[-1]]=1\nfor i in range(n-2,-1,-1):\n    if(A[i] in E):\n        Ans.append(Ans[-1])\n    else:\n        E[A[i]]=1\n        Ans.append(Ans[-1]+1)\n\nAnswer=\"\"\nfor i in range(m):\n    x=int(sys.stdin.readline())\n    x-=1\n    x=n-1-x\n    Answer+=str(Ans[x])+\"\\n\"\nsys.stdout.write(Answer)\n"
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
