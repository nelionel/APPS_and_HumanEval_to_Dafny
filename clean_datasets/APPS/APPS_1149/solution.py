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
        _SRC = "import fractions\ncount = 0\na = int(input())\n#n\n\nlistx = list(map(int, input().split(' ')))\nlisty = list(map(int, input().split(' ')))\nlistx.remove(listx[0])\nlisty.remove(listy[0])\nlistx = set(listx)\nlisty = set(listy)\nlistz = listx.union(listy)\nlistz=list(listz)\nlistw = [i+1 for i in range(a)]\nif listz == listw:\n    print(\"I become the guy.\")\n\nelse:\n    print(\"Oh, my keyboard!\")\n"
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
