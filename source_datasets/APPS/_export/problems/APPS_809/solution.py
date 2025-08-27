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
        _SRC = "n,k,a,b = map(int,input().split())\nA = []\nper = 0\nif a >= b:\n    per=0\n    while True:\n        if b == 0:\n            if a <=k:\n                A.append('G'*a)\n                break\n            else:\n                per = 1\n                break\n        else:\n            if a-b>=k-1:\n                a-=k\n                b-=1\n                A.append('G'*k + 'B')\n            elif a - b > 0:\n                A.append((a-b+1) * 'G' + 'B')\n                a -= (a-b+1)\n                b -= 1\n            else:\n                A.append('GB' * a)\n                break\nelse:\n    a,b=b,a\n    per=0\n    while True:\n        if b == 0:\n            if a <=k:\n                A.append('B'*a)\n                break\n            else:\n                per = 1\n                break\n        else:\n            if a-b>=k-1:\n                a-=k\n                b-=1\n                A.append('B'*k + 'G')\n            elif a - b > 0:\n                A.append((a-b+1) * 'B' + 'G')\n                a -= (a-b+1)\n                b -= 1\n            else:\n                A.append('BG' * a)\n                break\nif per == 1:\n    print('NO')\nelse:\n    print(''.join(map(str,A)))"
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
