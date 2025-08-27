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
        _SRC = "import sys\nimport math\n\nn, k = list(map(int,sys.stdin.readline().strip().split(' ')))\ngrid = []\nfor n0 in range(n):\n\tgrid.append([char for char in sys.stdin.readline().strip()])\n\nres = [[0 for i in range(n)] for j in range(n)]\n\nfor i in range(n):\n\tfor j in range(n):\n\t\tif grid[i][j] == '#':\n\t\t\tcontinue\n\t\tii, jj = i,j\n\n\t\tcpt = 0\n\t\twhile ii < n and cpt < k:\n\t\t\tif grid[ii][j] == '#':\n\t\t\t\tbreak\n\t\t\telse:\n\t\t\t\tcpt += 1\n\t\t\tii += 1\n\t\tif cpt == k:\n\t\t\tfor ii in range(i,i+k):\n\t\t\t\tres[ii][j] += 1\n\n\t\tcpt = 0\n\t\twhile jj < n and cpt < k:\n\t\t\tif grid[i][jj] == '#':\n\t\t\t\tbreak\n\t\t\telse:\n\t\t\t\tcpt += 1\n\t\t\tjj += 1\n\t\tif cpt == k:\n\t\t\tfor jj in range(j,j+k):\n\t\t\t\tres[i][jj] += 1\nans = [0,0]\nmaxsf = -1\nfor i in range(n):\n\tfor j in range(n):\n\t\tif res[i][j] > maxsf:\n\t\t\tans = [i,j]\n\t\t\tmaxsf = res[i][j]\nprint(ans[0]+1, ans[1]+1)\n\n\n\n\n\n\n\n"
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
