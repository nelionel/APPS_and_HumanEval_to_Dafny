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
        _SRC = "l=list(map(int,input().split()))\nl.insert(0,0)\nc1=[1,6,3,8,5,10,7,12,9,23,11,21,13,14,15,16,17,18,19,20,4,22,2,24]\nc2=[1,23,3,21,5,2,7,4,9,6,11,8,13,14,15,16,17,18,19,20,12,22,10,24]\nc3=[1,2,3,4,5,6,15,16,9,10,11,12,13,14,23,24,17,18,7,8,21,22,19,20]\nc4=[1,2,3,4,5,6,19,20,9,10,11,12,13,14,7,8,17,18,23,24,21,22,15,16]\nc5=[1,2,16,14,5,6,7,8,19,17,11,12,13,9,15,10,3,18,4,20,21,22,23,24]\nc6=[1,2,17,19,5,6,7,8,14,16,11,12,13,4,15,3,10,18,9,20,21,22,23,24]\nflag=0\nmark=0\nfor i in range(6):\n\tif(l[c1[4*i]] == l[c1[4*i+1]] == l[c1[4*i+2]] == l[c1[4*i+3]]):\n\t\tmark=1\n\telse:\n\t\tmark=0\n\t\tbreak\nif(mark):\n\tflag=1\n\nmark=0\nfor i in range(6):\n\tif(l[c2[4*i]] == l[c2[4*i+1]] == l[c2[4*i+2]] == l[c2[4*i+3]]):\n\t\tmark=1\n\telse:\n\t\tmark=0\n\t\tbreak\nif(mark):\n\tflag=1\n\nmark=0\nfor i in range(6):\n\tif(l[c3[4*i]] == l[c3[4*i+1]] == l[c3[4*i+2]] == l[c3[4*i+3]]):\n\t\tmark=1\n\telse:\n\t\tmark=0\n\t\tbreak\nif(mark):\n\tflag=1\n\nmark=0\nfor i in range(6):\n\tif(l[c4[4*i]] == l[c4[4*i+1]] == l[c4[4*i+2]] == l[c4[4*i+3]]):\n\t\tmark=1\n\telse:\n\t\tmark=0\n\t\tbreak\nif(mark):\n\tflag=1\n\nmark=0\nfor i in range(6):\n\tif(l[c5[4*i]] == l[c5[4*i+1]] == l[c5[4*i+2]] == l[c5[4*i+3]]):\n\t\tmark=1\n\telse:\n\t\tmark=0\n\t\tbreak\nif(mark):\n\tflag=1\n\nmark=0\nfor i in range(6):\n\tif(l[c6[4*i]] == l[c6[4*i+1]] == l[c6[4*i+2]] == l[c6[4*i+3]]):\n\t\tmark=1\n\telse:\n\t\tmark=0\n\t\tbreak\nif(mark):\n\tflag=1\n\nif(flag):\n\tprint(\"YES\")\nelse:\n\tprint(\"NO\")\n"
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
