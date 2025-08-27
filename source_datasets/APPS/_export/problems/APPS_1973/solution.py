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
        _SRC = "n = int(input())\nu = [int(u) for u in input().split()]\n\nNMAX = 100005\n\nsuma = [0 for _ in range(NMAX)]\ntotal = [0 for _ in range(NMAX)]\n\ndiferentes = 0\nsol = 0\nmaximo = 1\n\nfor i, v in enumerate(u):\n\tif total[v] == 0:\n\t\tdiferentes += 1\n\telse:\n\t\tsuma[total[v]] -= 1\n\ttotal[v] += 1\n\tsuma[total[v]] += 1\n\n\tmaximo = max(maximo, total[v])\n\n\t#print(i, v, \":\", diferentes)\n\t#print(suma)\n\t#print(total)\n\t#print(maximo, \":\", suma[maximo], suma[maximo+1], diferentes-1)\n\t#print(maximo, \":\", suma[maximo-1], suma[maximo], diferentes-1)\n\n\tif diferentes <= 1:\n\t\tsol = i\n\n\tif suma[maximo-1] == diferentes-1 and suma[maximo] == 1:\n\t\tsol = i\n\n\tif suma[maximo] == diferentes-1 and suma[1] == 1:\n\t\tsol = i\n\n\tif suma[1] == diferentes:\n\t\tsol = i\n\t\n\t#print(\"SOL\", sol)\n\nprint(sol+1)\n"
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
