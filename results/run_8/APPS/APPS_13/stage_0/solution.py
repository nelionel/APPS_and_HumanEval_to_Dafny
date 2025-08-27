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
        _SRC = "#This code is dedicated to Vlada S.\n\nclass Course:\n\tdef __init__(self, reqs, number):\n\t\tself.reqs = list(map(int, reqs.split()[1:]))\n\t\tself.available = False\n\t\tself.in_stack = False\n\t\tself.number = number\n\nn, k = list(map(int, input().split()))\nrequirements = list(map(int, input().split()))\ncourses = {}\n\nanswer = \"\"\n\nfor i in range(n):\n\tcourses[i + 1]= Course(input(), i + 1)\n\nfor i in range(len(requirements)):\n\trequirements[i] = courses[requirements[i]]\n\nwhile requirements:\n\tdata = {}\n\n\tcourse = requirements.pop()\n\n\tif not course.available:\n\t\trequirements.append(course)\n\n\t\tdone = True\n\n\t\tfor c in course.reqs:\n\t\t\tc = courses[c]\n\n\t\t\tif not c.available:\n\t\t\t\trequirements.append(c)\n\t\t\t\tdone = False\n\n\t\tif done:\n\t\t\tanswer += \" \" + str(course.number)\n\t\t\tcourse.available = True\n\t\telse:\n\t\t\tif course.in_stack:\n\t\t\t\tprint(-1)\n\t\t\t\tbreak\n\n\t\t\tcourse.in_stack = True\nelse:\n\tprint(answer.count(\" \"))\n\tprint(answer[1:])"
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
