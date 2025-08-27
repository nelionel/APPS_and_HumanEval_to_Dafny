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
        _SRC = "#!/usr/bin/env python3\n\nimport re\n\ntry:\n    while True:\n        a = [ ]\n        b = [ ]\n        for word in re.split(R\"[,;]\", input()):\n            (a if re.match(R\"^(0|[1-9][0-9]*)$\", word) else b).append(word)\n        print('\"%s\"' % ','.join(a) if a else '-')\n        print('\"%s\"' % ','.join(b) if b else '-')\n\nexcept EOFError:\n    pass\n"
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
