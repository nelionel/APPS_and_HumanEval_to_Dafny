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
        _SRC = "from sys import stdin, stdout, exit\n\nmod = 10**9 + 7\n\ndef modinv(x):\n    return pow(x, mod-2, mod)\n\nN = 2*10**5 + 10\nfacts = [1]*N\nfor i in range(1,N):\n    facts[i] = facts[i-1] * i\n    facts[i] %= mod\n\ndef binom(n, k):\n    ans = modinv(facts[k]) * modinv(facts[n-k])\n    ans %= mod\n    ans *= facts[n]\n    ans %= mod\n    return ans\n\n#print(\"Finished preprocess\")\n\nn, T = list(map(int, stdin.readline().split()))\nts = list(map(int, stdin.readline().split()))\n\nans = 0\ntotal = sum(ts)\nrunning = total\nlast_idx = n-1\nwhile running > T:\n    running -= ts[last_idx]\n    last_idx -= 1\n#print(last_idx+1)\n\nlast_bd = -1\nlast_sum = 0\nidx = last_idx\nwhile running + idx + 1 > T:\n    bd = T - running\n#    print(\"time remaining for\", idx+1, \"flips is\", bd)\n    cur_sum = last_sum + (binom(idx+1, last_bd) if last_bd >= 0 else 0)\n    cur_sum *= modinv(2)\n    cur_sum %= mod\n    for fresh in range(last_bd+1, bd+1):\n        cur_sum += binom(idx+1, fresh)\n        cur_sum %= mod\n #   print(\"pr of\", idx+1, \"flips is\", cur_sum, cur_sum / (2**(idx+1)))\n    ans += cur_sum * modinv(pow(2, idx+1, mod))\n    ans %= mod\n    running -= ts[idx]\n    last_bd = bd\n    last_sum = cur_sum\n    idx -= 1\n\n#print(idx+1, \"freebies\")\nans += idx+1\nans %= mod\nprint(ans)\n"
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
