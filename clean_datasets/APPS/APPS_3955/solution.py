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
        _SRC = "class Ortree():\n    def __init__(self, n, As):\n        size = 1\n        while n > size:\n            size *= 2\n        self.size = size\n        data = [0] * size + As[:] + [0] * (size - n)\n        for idx in range(self.size - 1, 0, -1):\n            idx2 = idx << 1\n            data[idx] = data[idx2] | data[idx2 + 1]\n        self.data = data\n    \n    def update(self, idx, val):\n        pos = idx + self.size\n        self.data[pos] = val\n        pos >>= 1\n        while pos:\n            pos2 = pos << 1\n            self.data[pos] = self.data[pos2] | self.data[pos2 + 1]\n            pos >>= 1\n        return self.data[1]\n\n\ndef solve(n, k, x, As):\n    As.sort(reverse= True)\n    xk = x**k\n    if n == 1:\n        As[0] *= xk\n        return As[0]\n    if is_simplecase(xk, As):\n        As[0] *= xk\n        return cumor(As)\n    return complexcase(n, xk, As)\n    \n\ndef cumor(As):\n    result = 0\n    for a in As:\n        result |= a\n    return result\n\ndef is_simplecase(xk, As):\n    len0 = len(bin(As[0] * xk))\n    len1 = len(bin(As[1] * xk))\n    return len0 > len1\n\ndef complexcase(n, xk, As):\n    len0 = len(bin(As[0] * xk))\n    for i, a in enumerate(As[1:], 1):\n        if len(bin(a * xk)) < len0:\n            end = i\n            rest = cumor(As[end:])\n            break\n    else:\n        end = n\n        rest = 0\n    ortree = Ortree(end, As[:end])\n    record = rest\n    for i in range(end):\n        score = ortree.update(i, As[i] * xk) | rest\n        if record < score:\n            record = score\n        ortree.update(i, As[i])\n    return record\n\nn, k, x = map(int, input().split())\nAs = list(map(int, input().split()))\nprint(solve(n, k, x, As))"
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
