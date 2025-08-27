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
        _SRC = "n=int(input())\r\narr=[0]+[int(x) for x in input().split()]\r\nused=[]\r\nans=[]\r\nfor i in range (1,n+1) :\r\n    d=[]\r\n    start,end=i,arr[i]\r\n    if i not in used :\r\n       d.append(i)\r\n       used.append(i)\r\n       while(True) :\r\n        d.append(end)\r\n        if end==start :\r\n            break\r\n        else :\r\n            used.append(end)\r\n            end=arr[end]\r\n    if len(d)>0 :\r\n        ans.append(d)\r\nprint(len(ans))\r\nfor i in ans :\r\n    print(*i)"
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
