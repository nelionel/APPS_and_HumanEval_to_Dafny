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
        _SRC = "# fast io\nfrom sys import stdin\n_data = iter(stdin.read().split('\\n'))\ninput = lambda: next(_data)\n\nN = 101\nMOD = 1000000007\n\ndef mul_vec_mat(v, a):\n    c = [0] * N\n    for i in range(N):\n        c[i] = sum(a[j][i] * v[j] % MOD for j in range(N)) % MOD\n    return c\n\ndef mul_vec_sparse_mat(v, a):\n    c = [0] * N\n    for i in range(N):\n        c[i] = sum(x * v[j] % MOD for j, x in a[i]) % MOD\n    return c\n\n_, x = [int(v) for v in input().split()]\na = [[0] * N for i in range(N)]\na[0][0] = 1\na[N - 1][0] = 1\nfor i in range(1, N - 1):\n    a[i][i + 1] = 1\nfor d in map(int, input().split()):\n    a[N - 1][N - d] += 1\nsa = [[] for i in range(N)]\nfor i in range(N):\n    for j in range(N):\n        if a[i][j] != 0:\n            sa[j].append((i, a[i][j]))\nr = [[1 if i == j else 0 for j in range(N)] for i in range(N)]\nwhile x > 0:\n    if x & 1:\n        r[0] = mul_vec_mat(r[0], a)\n        r[1] = mul_vec_mat(r[1], a)\n    aa = [[0] * N for i in range(N)]\n    aa[0] = mul_vec_mat(a[0], a)\n    aa[1] = mul_vec_mat(a[1], a)\n    for i in range(2, N):\n        aa[i] = mul_vec_sparse_mat(aa[i - 1], sa)\n    a = aa\n    x >>= 1\nfor i in range(2, N):\n    r[i] = mul_vec_sparse_mat(r[i - 1], sa)\nb = [0] * N\nb[0] = 1\nb[N - 1] = 1\nprint(sum(r[N - 1][i] * b[i] % MOD for i in range(N)) % MOD)"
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
