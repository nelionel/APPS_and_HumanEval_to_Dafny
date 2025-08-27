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
        _SRC = "n = int(input())\ngraph = [set() for tr in range(n+2)]\ni = 1\nwhile i < n:\n\tx, y = list(map(int, input().split()))\n\tgraph[x].add(y)\n\tgraph[y].add(x)\n\ti += 1\na = iter(map(int, input().split()))\ntry:\n\tassert next(a) == 1\n\tq = [1]\n\tfor v in q:\n\t\tgv = graph[v]\n\t\tgv1 = tuple(gv)\n\t\tfor tr2 in gv1:\n\t\t\tu = next(a)\n\t\t\tassert u in gv\n\t\t\tgv.remove(u)\n\t\t\tgraph[u].remove(v)\n\t\t\tq.append(u)\n\tprint(\"Yes\")\nexcept AssertionError:\n\tprint(\"No\")\n"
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
