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
        _SRC = "import collections\nimport math\ninput()\na = list(map(int, input().split()))\nb = list(map(int, input().split()))\ncounts = collections.defaultdict(int)\narbitrary = 0\nfor ai, bi in zip(a, b):\n    if ai == 0:\n        if bi == 0:\n            arbitrary += 1\n    else:\n        if bi == 0:\n            counts[(0, 0)] += 1\n        else:\n            if (ai < 0 and bi < 0) or (ai >= 0 and bi < 0):\n                ai = -ai\n                bi = -bi\n\n            g = math.gcd(-bi, ai)\n            counts[(-bi // g, ai // g)] += 1\n\nif counts:\n    print(max(counts.values()) + arbitrary)\nelse:\n    print(arbitrary)\n"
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
