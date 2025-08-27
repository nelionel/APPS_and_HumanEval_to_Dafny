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
        _SRC = "import sys\ninput = sys.stdin.readline\n\nt=int(input())\nfor test in range(t):\n    n=int(input())\n    A=list(map(int,input().split()))\n\n    ANS=[]\n    SET=set()\n\n    NOW=1\n    while not (NOW in SET):\n        ANS.append(NOW)\n        SET.add(NOW)\n        NOW=NOW-A[NOW-1]\n\n    x=ANS.index(NOW)\n\n    print(len(ANS[x:]))\n    print(*ANS[x:])\n"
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
