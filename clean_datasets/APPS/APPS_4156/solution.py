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
        _SRC = "stops, cap = map(int,input().split())\n\na = list(map(int,input().split()))\n\nstart_max = cap\nstart_min = 0\n\ncurrent = 0\nfor x in a:\n    current += x\n    start_max = min(cap-current, start_max)\n    start_min = max(start_min,-current)\n    if abs(current) > cap:\n        print (0)\n        break\nelse:\n    if start_max<start_min:\n        print (0)\n    else:\n        print (start_max-start_min + 1)"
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
