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
        _SRC = "from collections import Counter\ndef rwh_primes(n):\n    sieve = [True] * n\n    for i in range(3,int(n**0.5)+1,2):\n        if sieve[i]:\n            sieve[i*i::2*i]=[False]*((n-i*i-1)//(2*i)+1)\n    return [2] + [i for i in range(3,n,2) if sieve[i]]\n\nprimes = rwh_primes(2750132)\nsprimes = set(primes)\n\ndef dl(x):\n  if x in sprimes:\n    return None\n  for p in primes:\n    if x % p == 0:\n      return x // p\n    elif p * p > x:\n      return None\n\nn = int(input())\na = sorted(map(int, input().split()), reverse = True)\nsa = set(a)\nr = []\nx = Counter()\np1 = []\np2 = []\nfor v in a:\n  if v in x and x[v] > 0:\n    x[v] -= 1\n    continue\n  d = dl(v)\n  if d and d in sa:\n    x[d] += 1\n    r.append(v)\n  elif v in sprimes:\n    p1.append(v)\n  else:\n    p2.append(v)\nx = Counter()\ny = 0\nfor v in reversed(p1):\n  if v in x and x[v] > 0:\n    x[v] -= 1\n    continue\n  r.append(v)\n  if v < len(primes)+1:\n    x[primes[v-1]] += 1\n  else:\n    y += 1\nz = (len(p2) - y)//2\nr.extend(p2[::-1][y:y+z])\nprint(*r)\n\n"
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
