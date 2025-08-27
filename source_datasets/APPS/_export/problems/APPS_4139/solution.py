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
        _SRC = "def readinput():\n    n=int(input())\n    return n\n\ndef main(n):\n    stock=[]\n    for _ in range(10):\n        stock.append([])\n\n    stock[0].append('')\n    for m in range(1,10):\n        for i in range(len(stock[m-1])):\n            stock[m].append(stock[m-1][i]+'3')\n            stock[m].append(stock[m-1][i]+'5')\n            stock[m].append(stock[m-1][i]+'7')\n    #print(stock)\n    count=0\n    for m in range(3,10):\n        for i in range(len(stock[m])):\n            if int(stock[m][i]) <= n and '3' in stock[m][i] and '5' in stock[m][i] and '7' in stock[m][i]:\n                count+=1\n                #print(stock[m][i])\n    return count\n\ndef __starting_point():\n    n=readinput()\n    ans=main(n)\n    print(ans)\n\n__starting_point()"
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
