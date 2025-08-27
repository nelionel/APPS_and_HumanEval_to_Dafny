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
        _SRC = "\na,b,mod = list(map(int, input().split()))\n\ng = [2] * a\nfor i in range(b):\n    t = input()\n    for x, y in  enumerate(t):\n        if y == '1':\n            g[x] -= 1\n\none = two = 0\nfor q in g:\n    if q < 0:\n        print(0)\n        return\n\n    if q == 1:\n        one+=1\n    if q == 2:\n        two+=1\n\n\n\nmat = [[0]*600 for x in range(600)]  \nmat[0][0] = 1\n#int(one, two)\nfor j in range(a + 1):\n    for i in range(a + 1):\n        if i-2>=0:\n            mat[i][j] += i*(i-1) // 2 * mat[i-2][j];\n            #print('in',i,j, mat[i][j], i*(i-1)//2, mat[i-2][j], i-2, mat[0][0])\n        if j-1>=0:\n            mat[i][j] += i*j * mat[i][j -1];\n        if j-2>=0 :\n            mat[i][j] += j *(j-1)//2 * mat[i+2][j -2];\n        mat[i][j] %= mod\n\n#print(mat[2][0])\n#print(mat[0][2])\nprint(mat[one][two])\n"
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
