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
        _SRC = "from collections import deque\nK=int(input())\n\n\nINF=10**9\nres=[INF]*(K)\nres[1]=1\nq=deque()\nq.append(1)\nwhile q:\n    r=q.popleft()\n    if r==0:\n        break\n    nr=(r+1)%K\n    if res[r]<res[nr]:\n        res[nr]=res[r]+1\n        q.append(nr)\n    nr=(10*r)%K\n    if res[r]<res[nr]:\n        res[nr]=res[r]\n        q.appendleft(nr)\nprint(res[0])"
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
