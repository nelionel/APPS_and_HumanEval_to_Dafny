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
        _SRC = "n=int(input())\nfor i in range(n):\n    s=list(input())\n    s=[int(i) for i in s]\n    try:\n        s.remove(0)\n        x=sum(s)\n        if x%3==0:\n            if len([i for i in s if i%2==0])>0:\n                print(\"red\")\n            else:\n                print(\"cyan\")\n        else:\n            print(\"cyan\")\n    except:\n        print(\"cyan\")\n"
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
