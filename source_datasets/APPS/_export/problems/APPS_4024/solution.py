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
        _SRC = "import sys\nimport itertools\n\ninputs = sys.stdin.read().split()\nlen_string = int(inputs[0])\ndesired_size = int(inputs[1])\nstring = inputs[2]\n\nsize = 0\ncost = 0\ncur_set = set()\ncur_set.add(string)\nfor i in range(len_string, -1, -1):\n    cur_size = len(cur_set)\n    if size+cur_size >= desired_size:\n        cost += (desired_size-size)*(len_string-i)\n        size = desired_size\n        break\n    cost += cur_size*(len_string-i)\n    size += cur_size\n    \n    new_set = set()\n    for substr in cur_set:\n        for i in range(len(substr)):\n            new_set.add(substr[:i]+substr[(i+1):])\n    cur_set = new_set\n\nif size >= desired_size: sys.stdout.write(str(cost)+\"\\n\")\nelse: sys.stdout.write(\"-1\\n\")"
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
