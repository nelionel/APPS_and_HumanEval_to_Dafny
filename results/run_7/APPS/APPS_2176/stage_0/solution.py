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
        _SRC = "import sys\nfrom collections import Counter\ndef input():\n\treturn sys.stdin.readline()[:-1]\n\nMOD = 998244353\nn = int(input())\nfact = [1]\nfor i in range(1, n+1):\n\tfact.append((fact[-1]*i)%MOD)\n\nseq = []\nca, cb = Counter(), Counter()\nfor _ in range(n):\n\ta, b = map(int, input().split())\n\tca[a] += 1\n\tcb[b] += 1\n\tseq.append((a, b))\n\nans = fact[n]\nans %= MOD\n#print(ans)\n\nres = 1\nfor v in ca.values():\n\tres *= fact[v]\n\tres %= MOD\nans -= res\nans %= MOD\n#print(ans)\n\nres = 1\nfor v in cb.values():\n\tres *= fact[v]\n\tres %= MOD\nans -= res\n#print(ans)\n\nseq.sort(key=lambda x: (x[0], x[1]))\ncur = seq[0][0]\nres = 1\nM = 1\nctmp = Counter()\nfor i in range(n):\n\tif seq[i][0] == cur:\n\t\tctmp[seq[i][1]] += 1\n\t\tM = max(M, seq[i][1])\n\telse:\n\t\tif seq[i][1] < M:\n\t\t\tres = 0\n\t\t\tbreak\n\t\ttmp = 1\n\t\tfor v in ctmp.values():\n\t\t\ttmp *= fact[v]\n\t\t\ttmp %= MOD\n\t\tres *= tmp\n\t\tres %= MOD\n\t\tctmp = Counter()\n\t\tctmp[seq[i][1]] += 1\n\t\tcur = seq[i][0]\n\t\tM = max(M, seq[i][1])\ntmp = 1\nfor v in ctmp.values():\n\ttmp *= fact[v]\n\ttmp %= MOD\nres *= tmp\nres %= MOD\n\nans += res\nans %= MOD\nprint(ans)"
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
