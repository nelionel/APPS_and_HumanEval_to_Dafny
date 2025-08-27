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
        _SRC = "import collections\n\nExam = collections.namedtuple(\"Exam\", ['a', 'b'])\n\nn = int(input())\nexams = [ ]\nfor i in range(n):\n    exams.append(Exam(*list(map(int, input().split()))))\nexams.sort()\ntoday = 0\nfor e in exams:\n    today = e.b if e.b >= today else e.a\nprint(today)\n"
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
