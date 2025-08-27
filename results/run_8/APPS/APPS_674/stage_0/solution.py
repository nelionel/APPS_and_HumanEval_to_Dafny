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
        _SRC = "n = int(input())\n\nwrong_str = False\n\nstrings = []\nsets = []\nfor _ in range(n):\n    new_string = input()\n    new_string_set = set(new_string)\n    if len(new_string) != len(new_string_set):\n        wrong_str = True\n        break\n\n    strings.append(new_string)\n    sets.append(new_string_set)\n\nif wrong_str:\n    print(\"NO\")\n    return\n\n\nconnections = []\nfor _ in range(n):\n    connections.append((-1,-1))\n\nchanged = True\n\nwhile changed:\n\n    changed = False\n\n    for i in range(len(strings)):\n\n        if strings[i] == None:\n            continue\n\n        for j in range(i + 1, len(strings)):\n\n            if strings[j] == None:\n                continue\n\n            if len(set(strings[i]).intersection(set(strings[j]))) == 0:\n                continue\n\n            a = strings[i]\n            b = strings[j]\n\n            #print(a, b)\n\n            if b in a:\n                strings[j] = None\n                changed = True\n            elif a in b:\n                strings[i] = b\n                strings[j] = None\n                changed = True\n            else:\n\n                is_ok = False\n\n                start_index = a.find(b[0])\n                if start_index != -1 and a[start_index:] in b:\n                    strings[i] += strings[j][len(a) - start_index:]\n                    strings[j] = None\n                    is_ok = True\n                    changed = True\n\n                if not is_ok:\n                    start_index = b.find(a[0])\n                    if start_index != -1 and  b[start_index:] in a:\n                        strings[i] = strings[j] + strings[i][len(b) - start_index:]\n                        strings[j] = None\n                        is_ok = True\n                        changed = True\n\n                if not is_ok:\n                    print(\"NO\")\n                    return\n\n\n\n\n        if wrong_str:\n            print(\"NO\")\n            return\n\n    strings = [x for x in strings if x is not None]\n\nwhole_str = \"\".join(strings)\n\nif len(whole_str) != len(set(whole_str)):\n    print(\"NO\")\n    return\n\nprint(\"\".join(sorted(strings)))\n\n\n\n"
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
