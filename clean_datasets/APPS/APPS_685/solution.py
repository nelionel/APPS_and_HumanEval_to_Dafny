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
        _SRC = "from bisect import bisect_left\n\nn, h = map(int, input().split())\nx1, x2 = map(int, input().split())\nif n == 1:\n\tprint(h + x2 - x1)\nelse:\n\tgap_sum = [0]\n\tairflow_sum = [x2 - x1]\n\tfor _ in range(n - 1):\n\t\toldx1, oldx2 = x1, x2\n\t\tx1, x2 = map(int, input().split())\n\t\tgap_sum.append(gap_sum[-1] + x1 - oldx2)\n\t\tairflow_sum.append(airflow_sum[-1] + x2 - oldx2)\n\n\t#print(gap_sum)\n\t#print(airflow_sum)\n\n\tans = h\n\tfor i in range(n):\n\t\tcnt = bisect_left(gap_sum, h + gap_sum[i])\n\t\tif i == 0:\n\t\t\tres = airflow_sum[cnt-1] + h - gap_sum[cnt-1]\n\t\telse:\n\t\t\tres = airflow_sum[cnt-1] - (airflow_sum[i-1] + gap_sum[i] - gap_sum[i - 1]) + h - (gap_sum[cnt-1] - gap_sum[i])\n\n\t\tif res > ans:\n\t\t\tans = res\n\tprint(ans)"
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
