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
        _SRC = "speeds = [1000000]\novertakes = [True]\ncount = 0\nspeed = 0\nn = int(input())\nfor e in range(n):\n  inp = list(map(int, input().split()))\n  # print(inp)\n  if inp[0] == 4:\n    overtakes.append(True)\n  elif inp[0] == 6:\n    overtakes.append(False)\n  elif inp[0] == 5:\n    speeds.append(1000000)\n  elif inp[0] == 3:\n    speeds.append(inp[1])\n    while speed > speeds[-1]:\n      count += 1\n      speeds.pop()\n      \n  elif inp[0] == 2:\n    while not overtakes[-1]:\n      count += 1\n      overtakes.pop()\n  else:\n    while inp[1] > speeds[-1]:\n      count += 1\n      speeds.pop()\n    speed = inp[1]\n  \nprint(count)\n\"\"\"\nPolycarp changes the speed of his car to specified (this event comes with a positive integer number);\nPolycarp's car overtakes the other car;\nPolycarp's car goes past the \"speed limit\" sign (this sign comes with a positive integer);\nPolycarp's car goes past the \"overtake is allowed\" sign;\nPolycarp's car goes past the \"no speed limit\";\nPolycarp's car goes past the \"no overtake allowed\";\n\"\"\""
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
