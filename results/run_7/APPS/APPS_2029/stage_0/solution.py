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
        _SRC = "inp1 = input()\nis1 = inp1.split(\" \")\nnodeCount = int(is1[0])\nsum = float(is1[1])\nnodes = [0 for x in range(nodeCount)]\ninp2 = []\nfor z in range(nodeCount-1):\n    inp2.append(input())\nfor reb in inp2:\n    rebs = reb.split(\" \")\n    i = int(rebs[0])-1\n    nodes[i] = nodes[i]+1\n    i = int(rebs[1])-1\n    nodes[i] = nodes[i]+1\nnodes = [x for x in nodes if x == 1]\nprint(sum*2/len(nodes))\n"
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
