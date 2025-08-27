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
        _SRC = "# \u7d20\u56e0\u6570\u5206\u89e3\ndef prime_decomposition(n):\n    i = 2\n    table = []\n    while i * i <= n:\n        while n % i == 0:\n            n //= i\n            table.append(i)\n        i += 1\n    if n > 1:\n        table.append(n)\n    return table\nimport sys\ninput = sys.stdin.readline\nN = int(input())\nA = list(map(int, input().split()))\n# \u304b\u3051\u3089\u3092\u79fb\u52d5\u3055\u305b\u3066\u5171\u901a\u56e0\u6570\u3092\u6301\u3064\u3088\u3046\u306b\u3059\u308b\nsu = sum(A)\nif su == 1:\n    print(-1)\n    return\nprimes = sorted(set(prime_decomposition(su)))\nans = 10**18\n\nfor p in primes:\n    an = 0\n    half = p >> 1\n    cnt = 0\n    for a in A:\n        a %= p\n        cnt += a\n        if cnt <= half:\n            an += cnt\n        else:\n            if cnt < p:\n                an += p - cnt\n            else:\n                cnt -= p\n                if cnt <= half:\n                    an += cnt\n                else:\n                    an += p - cnt\n        if ans <= an:\n            break\n    else:\n        ans = min(ans, an)\nprint(ans)\n"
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
