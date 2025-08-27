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
        _SRC = "def isZ(a):\n    return a == int(a)\ndef geom(a,b,c,d):\n    if 0 in (a,b,c,d) and not (a==b==c==d==0):\n        return False\n    if(b/a==c/b==d/c):\n        nxt = d * (d/c)\n        if not isZ(nxt): return False\n        print(int(nxt))\n        return True\n    return False\ndef ar(a,b,c,d):\n    if(b-a==c-b==d-c):\n        print(int(2*d-c))\n        return True\n    return False\n\na,b,c,d = map(float,input().split())\nif not geom(a,b,c,d) and not ar(a,b,c,d):\n    print(42)"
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
