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
        _SRC = "n, m = input().split()\nn = int(n)\nm = int(m)\na = []\nN = n\nfor i in range(n) :\n    a.append(input().split())\n    \nfor i in range(n) :\n    if a[i][0].find('*') == -1 :\n        n-=1\n    else :\n        break\nif n != 1 :\n    for i in range(len(a)-1,-1,-1) :\n        if a[i][0].find('*') == -1 :\n            n-=1\n        else :\n            break\n#print(n)\n\nM = m\nbr = 0\nfor i in range(m) :\n    count = 0\n    for j in range(len(a)) :\n        if a[j][0][i] != ('*') :\n            count+=1\n        else :\n            br = 1\n            break\n    if br == 1 :\n        break\n    if count == N :\n        m-=1\nbr = 0\nif m != 1 :\n    for i in range(M-1,-1,-1) :\n        count = 0\n        for j in range(len(a)) :\n            if a[j][0][i] != ('*') :\n                count+=1\n            else :\n                br = 1\n                break\n        if br == 1 :\n            break\n        if count == N :\n            m-=1\n#print(m)\nif m > n :\n    print(m)\nelse :\n    print(n)\n"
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
