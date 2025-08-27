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
        _SRC = "import sys, math\ns=input()\npal='AHIMOoTUVvWwXxY'\nn=len(s)\nl=0\nr=n-1\nflag=True\nfir='pq'\nsec='bd'\nwhile l<=r:\n    if s[l]==s[r] and s[l] in pal:\n        l+=1\n        r-=1\n        continue\n    elif s[l]==s[r]:\n        flag=False\n        break\n    elif (s[l] in fir) and (s[r] in fir):\n        l+=1\n        r-=1\n        continue\n    elif (s[l] in sec) and (s[r] in sec):\n        l+=1\n        r-=1\n        continue\n    else:\n        flag=False\n        break\nif flag:\n    print('TAK')\nelse:\n    print('NIE')\n    \n"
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
