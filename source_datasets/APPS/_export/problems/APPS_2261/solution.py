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
        _SRC = "import itertools\nimport math\n\ndef minusv(L):\n    return [-x for x in L]\n\ndef adamar(M):\n    return [L*2 for L in M] + [L + minusv(L) for L in M]\n\nk = int(input())\na = [[1]]\nfor i in range(k):\n    a = adamar(a)\nfor L in a:\n    print(''.join(['+' if c==1 else '*' for c in L]))\n\n"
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
