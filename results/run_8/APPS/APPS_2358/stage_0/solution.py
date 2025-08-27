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
        _SRC = "s = input()\nres = []\ni = 0\nj = len(s)-1\nwhile i<j:\n    if s[i]==\"(\" and s[j]==\")\":\n        res.append(i+1)\n        res.append(j+1)\n        i+=1\n        j-=1\n    else:\n        if s[i]==\")\":\n            i+=1\n        else:\n            j-=1\n\nif len(res)==0:\n    print(0)\nelse:\n    print(1)\n    print(len(res))\n    res.sort()\n    print(*res,sep=\" \")"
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
