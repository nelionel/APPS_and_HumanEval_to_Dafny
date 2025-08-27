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
        _SRC = "#!/usr/bin/env python3\n\ndef main():\n    class Node:\n        def __init__(self):\n            self.children = [ ]\n\n    n = int(input())\n    nodes = [Node() for i in range(n)]\n    for i in range(1, n):\n        p = int(input())\n        nodes[p - 1].children.append(nodes[i])\n    ok = all(\n        len([child for child in node.children if not child.children]) >= 3\n        for node in nodes\n        if node.children\n    )\n    print(\"Yes\" if ok else \"No\")\n\ntry:\n    while True:\n        main()\nexcept EOFError:\n    pass\n"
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
