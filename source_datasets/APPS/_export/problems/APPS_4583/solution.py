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
        _SRC = "\nS = input()\n\na = int(S[0])\nb = int(S[1])\nc = int(S[2])\nd = int(S[3])\n\nif a+b+c+d==7:\n    print('{}+{}+{}+{}=7'.format(a,b,c,d))\nelif a+b+c-d==7:\n    print('{}+{}+{}-{}=7'.format(a,b,c,d))\nelif a+b-c+d==7:\n    print('{}+{}-{}+{}=7'.format(a,b,c,d))\nelif a+b-c-d==7:\n    print('{}+{}-{}-{}=7'.format(a,b,c,d))\nelif a-b+c+d==7:\n    print('{}-{}+{}+{}=7'.format(a,b,c,d))\nelif a-b+c-d==7:\n    print('{}-{}+{}-{}=7'.format(a,b,c,d))\nelif a-b-c-d==7:\n    print('{}-{}-{}-{}=7'.format(a,b,c,d))\nelif a-b-c+d==7:\n    print('{}-{}-{}+{}=7'.format(a,b,c,d))"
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
