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
        _SRC = "n = int(input())\nlst = [int(x) for x in input().split()]\ntmp = [False] * 100007\ntmp2 = [False] * 100007\n\nfor x in lst:\n\ttmp[x] = True\n\n\n\nanswer, index = [], 1\nfor x in lst:\n\tif not tmp2[x] and x <= len(lst):\n\t\tanswer.append(x)\n\t\ttmp2[x] = True\n\telse:\n\t\twhile tmp[index]:\n\t\t\tindex += 1\n\t\ttmp[index] = True\n\t\tanswer.append(index)\n\n\nprint(' '.join(map(str, answer)))"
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
