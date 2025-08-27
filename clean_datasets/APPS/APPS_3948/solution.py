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
        _SRC = "from collections import defaultdict\n\nn, k = list(map(int, input().split()))\n\nconnections = defaultdict(set)\n\nfor _ in range(n-1):\n\tu, v = list(map(int, input().split()))\n\tconnections[u].add(v)\n\tconnections[v].add(u)\n\nleafs = set()\nfor node in connections:\n\tif len(connections[node])==1:\n\t\tleafs.add(node)\n\nsteps = 0\nis_correct = True\nwhile is_correct and steps<=k:\n\tnew_leafs = set()\n\tfor x in leafs:\n\t\tif len(connections[x])>1:\n\t\t\tis_correct = False\n\t\t\t#print(\"Len of %d more than one\"%x)\n\t\t\tbreak\n\t\troot = list(connections[x])[0]\n\t\tif len(connections[root])<4 and len(leafs)!=3:\n\t\t\tis_correct = False\n\t\t\t#print(\"x: %d Len of root %d less than three\"%(x,root))\n\t\t\t#print(connections[root])\n\t\t\tbreak\n\tif not is_correct:\n\t\tbreak\n\tfor x in leafs:\n\t\troot = list(connections[x])[0]\n\t\tnew_leafs.add(root)\n\t\tconnections[root].remove(x)\n\tleafs = new_leafs\n\tsteps += 1\n\tif len(leafs)==1 and len(connections[list(leafs)[0]])==0:\n\t\tbreak\n\n#print(\"steps is %d\"%steps)\nif is_correct and steps==k:\n\tprint(\"Yes\")\nelse:\n\tprint('No')\n"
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
