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
        _SRC = "n, m = list(map(int, input().strip().split(' ')))\nmat1, mat2 = [], []\nfor i in range(0, n): mat1.append(tuple(input().strip()))\nfor i in range(0, m): mat2.append(tuple(input().strip()))\nix, jx, flg = -1, -1, 0\nmatr, matc = [], []\nfor i in range(0, n-m+1):\n\tsi, se = i, i+m\n\tmatr.append(hash(tuple(mat1[si:se])))\n\tmatcur2 = []\n\tfor c2i in range(0, m): matcur2.append(tuple(mat2[c2i][si:se]))\n\tmatc.append(hash(tuple(matcur2)))\nnx = len(matr)\nix, jx = -1, -1\nfor ix in range(0, nx):\n\tflg=0\n\tfor jx in range(0, nx):\n\t\tif matr[ix]==matc[jx]:\n\t\t\tflg=1\n\t\t\tbreak\n\tif flg==1: break\nprint(str(ix+1)+\" \"+str(jx+1))"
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
