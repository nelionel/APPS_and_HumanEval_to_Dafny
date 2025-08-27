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
        _SRC = "\"\"\"\nCodeforces April Fools Contest 2014 Problem I\n\nAuthor  : chaotic_iak\nLanguage: Python 3.3.4\n\"\"\"\n\nclass InputHandlerObject(object):\n    inputs = []\n\n    def getInput(self, n = 0):\n        res = \"\"\n        inputs = self.inputs\n        if not inputs: inputs.extend(input().split(\" \"))\n        if n == 0:\n            res = inputs[:]\n            inputs[:] = []\n        while n > len(inputs):\n            inputs.extend(input().split(\" \"))\n        if n > 0:\n            res = inputs[:n]\n            inputs[:n] = []\n        return res\nInputHandler = InputHandlerObject()\ng = InputHandler.getInput\n\n############################## SOLUTION ##############################\n\n# ?(_/____+_______*__-_____*______-___):-__<___,___<____,____<_____,_____<______,______<_______.\n\ngolorp = input().split(\":-\")\ngolorp[0] = golorp[0][2:]\n\nct = 0\njaws = []\nfor x in range(len(golorp[0])):\n    if golorp[0][x] == \"_\":\n        ct += 1\n    else:\n        jaws.append(ct)\n        ct = 0\n\nct = 0\nconditionsraw = []\nfor x in range(len(golorp[1])):\n    if golorp[1][x] == \"_\":\n        ct += 1\n    else:\n        conditionsraw.append(ct)\n        conditionsraw.append(golorp[1][x])\n        ct = 0\n\nconditions = []\nfor x in range(0, len(conditionsraw)//4):\n    if conditionsraw[4*x+1] == \">\":\n        conditions.append((conditionsraw[4*x+2], conditionsraw[4*x]))\n    else:\n        conditions.append((conditionsraw[4*x], conditionsraw[4*x+2]))\n\ninedges = [[-1]] * (max(jaws) + 1)\noutedges = [[-1]] * (max(jaws) + 1)\nval = [-1] * (max(jaws) + 1)\nprocessed = [False] * (max(jaws) + 1)\nfor x in jaws:\n    inedges[x] = []\n    outedges[x] = []\n\nfor x, y in conditions:\n    inedges[y].append(x)\n    outedges[x].append(y)\n\nfor i in range(10):\n    for x in jaws:\n        if not inedges[x] and not processed[x]:\n            val[x] += 1\n            processed[x] = True\n            for y in outedges[x]:\n                val[y] = max(val[y], val[x])\n                inedges[y].remove(x)\n\nfailure = False\nfor x in jaws:\n    if not processed[x] or val[x] > 9:\n        failure = True\n        break\n\nif failure:\n    print(\"false\")\nelse:\n    s = \"\"\n    for x in jaws:\n        s += str(val[x])\n    print(s)"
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
