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
        _SRC = "n, f1, f2, f3, c = list(map(int,input().split()))\nmat = [[1,1,1],[1,0,0],[0,1,0]]\nfinal = [[1,0,0],[0,1,0],[0,0,1]]\nnn = n - 3\nN = 10**9 + 6\ndef prod(a, b):\n\tm = [[0,0,0],[0,0,0],[0,0,0]]\n\tfor i in range(3):\n\t\tfor j in range(3):\n\t\t\tm[i][j] = (a[i][0]*b[0][j] + a[i][1]*b[1][j]+a[i][2]*b[2][j]) % N\n\treturn m\nwhile nn > 0:\n\tif nn % 2 == 1:\n\t\tfinal = prod(final, mat)\n\tmat = prod(mat,mat)\n\tnn //= 2\nq = (final[0][0] * 3 + final[0][1] * 2 + final[0][2] * 1) % N\np = q - (n%N) + N\n# p to potega c\nef3 = (final[0][0] * 1) % N\nef2 = (final[0][1] * 1) % N\nef1 = (final[0][2] * 1) % N\n# print f1^ef1 *f2^ef2*f3^ef3 * c^p\ndef pot(a,w):\n\twyn = 1\n\twhile w > 0:\n\t\tif w%2 == 1:\n\t\t\twyn = (wyn * a) % (N+1)\n\t\ta = (a * a) % (N+1)\n\t\tw //= 2\n\treturn wyn\nl1 = pot(f1, ef1)\nl2 = pot(f2, ef2)\nl3 = pot(f3, ef3)\nl4 = pot(c, p)\nc = (l1*l2*l3*l4)%(N+1)\nprint(c)"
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
