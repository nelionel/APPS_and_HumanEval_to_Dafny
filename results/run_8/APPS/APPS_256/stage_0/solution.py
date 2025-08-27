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
        _SRC = "a,b=list(map(int,input().split()))\nc,d=list(map(int,input().split()))\n\n\nx,y=list(map(int,input().split()))\nz,w=list(map(int,input().split()))\n\n\nTeam1=False\nTeam2=False\nif(a>w and a>y and d>x and d>z):\n    Team1=True\n\nif(c>w and c>y and b>x and b>z):\n    Team1=True\n\nif(((x>b and w>c) or (z>b and y>c)) and ((x>d and w>a) or (z>d and y>a))):\n    Team2=True\n\n\nif(Team1):\n    print(\"Team 1\")\nelif(Team2):\n    print(\"Team 2\")\nelse:\n    print(\"Draw\")\n"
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
