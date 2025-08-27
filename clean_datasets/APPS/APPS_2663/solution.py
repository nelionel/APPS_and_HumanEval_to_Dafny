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
        _SRC = "\n\nimport heapq\n\n\ndef contig(p, A):\n ans = []\n n = len(A)\n for i in range(n):\n  for j in range(i, n):\n   if i == j:\n    ans.append(p[i])\n   else:\n    ans.append(p[j] - p[i])\n return ans\n\n\ndef solver(N, K, A):\n a = []\n prefix = [A[0]]\n for x in A[1:]:\n  prefix.append(prefix[-1] + x)\n\n return heapq.nlargest(K, contig(prefix, A))\n\n\ndef __starting_point():\n N, K = list(map(int, input().split()))\n A = list(map(int, input().split()))\n\n print(' '.join([str(i) for i in solver(N, K, A)]))\n\n__starting_point()"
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
