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
        _SRC = "import re\nfrom collections import Counter\n\nclass Task:\n\tanswer = []\n\tstr = \"\"\n\t\n\tdef getData(self):\n\t\tx = 0\n\t\tself.str = input()\n\t\n\tdef solve(self):\n\t\tlist = re.findall(\"\\\".*?\\\"|[^ ]+\", self.str)\n\t\tself.answer = [\"<\" + x.replace(\"\\\"\", \"\") + \">\" for x in list]\n\t\n\tdef printAnswer(self):\n\t\tfor x in self.answer:\n\t\t\tprint(x)\n\ntask = Task();\ntask.getData();\ntask.solve();\ntask.printAnswer();\n"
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
