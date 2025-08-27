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
        _SRC = "X=[]\nY=[]\nPoints=[]\nk=False\nfor i in range(8):\n    x,y=list(map(int,input().split()))\n    X.append(x)\n    Y.append(y)\n    if([x,y] in Points):\n        k=True\n    Points.append([x,y])\nX.sort()\nY.sort()\n\nif(len(set(X))!=3 or len(set(Y))!=3 or k):\n    print(\"ugly\")\n\nelif(X.count(X[0])!=3 or X.count(X[3])!=2 or X.count(X[5])!=3):\n    print(\"ugly\")\n\nelif(Y.count(Y[0])!=3 or Y.count(Y[3])!=2 or Y.count(Y[5])!=3):\n    print(\"ugly\")\n\nelif([X[3],Y[3]] in Points):\n    print(\"ugly\")\n\nelse:\n    print(\"respectable\")\n"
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
