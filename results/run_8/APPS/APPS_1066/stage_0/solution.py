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
        _SRC = "N,K=input().split()\nN,K=int(N),int(K)\n\nif(N%2==0):\n    if(K<=N//2):\n        print(2*K-1)\n    else:\n        K-=N//2\n        print(2*K)\n\nelse:\n    if(K<=N//2+1):\n        print(2*K-1)\n    else:\n        K-=N//2+1\n        print(2*K)\n\n"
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
