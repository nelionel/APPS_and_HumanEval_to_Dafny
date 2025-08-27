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
        _SRC = "def main():\n    s = input().split()\n    n, m, k = int(s[0]), int(s[1]), int(s[2])\n    processor = []\n    for x in range(n):\n        for y in range(m):\n            s = input()\n            for z in s:\n                processor.append(int(z) == 1)\n        if x < n - 1:\n            emptyLine = input()\n    counter = 0\n    mk = m * k\n    nmk = n * mk\n    for i in range(nmk):\n        if not processor[i]:\n            continue\n        # back\n        if i >= mk:\n            if processor[i - mk]:\n                # front\n                if i < (nmk - mk):\n                    if processor[i + mk]:\n                        counter += 1\n                        continue\n                # right\n                if (i % k) < (k - 1):\n                    if processor[i + 1]:\n                        if not processor[i - mk + 1]:\n                            counter += 1\n                            continue\n                # down\n                if (i % mk) < (mk - k):\n                    if processor[i + k]:\n                        if not processor[i - mk + k]:\n                            counter += 1\n                            continue\n        # left\n        if (i % k) > 0:\n            if processor[i - 1]:\n                # front\n                if i < (nmk - mk):\n                    if processor[i + mk]:\n                        if not processor[i + mk - 1]:\n                            counter += 1\n                            continue\n                # right\n                if (i % k) < (k - 1):\n                    if processor[i + 1]:\n                        counter += 1\n                        continue\n                # down\n                if (i % mk) < (mk - k):\n                    if processor[i + k]:\n                        if not processor[i + k - 1]:\n                            counter += 1\n                            continue\n        # up\n        if (i % mk) >= k:\n            if processor[i - k]:\n                # front\n                if i < (nmk - mk):\n                    if processor[i + mk]:\n                        if not processor[i + mk - k]:\n                            counter += 1\n                            continue\n                # right\n                if (i % k) < (k - 1):\n                    if processor[i + 1]:\n                        if not processor[i - k + 1]:\n                            counter += 1\n                            continue\n                # down\n                if (i % mk) < (mk - k):\n                    if processor[i + k]:\n                        counter += 1\n                        continue\n    print(counter)\n\n\nmain()\n"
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
