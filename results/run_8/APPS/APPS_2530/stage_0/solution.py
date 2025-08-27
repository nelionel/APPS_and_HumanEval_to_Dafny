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
        _SRC = "\nN,M = [int(i) for i in input().split()]\n\nget_country = {}\nfor i in range(N):\n    name,country = input().split()\n    get_country[name] = country\n\ncountry_votes = {}\nname_votes = {}\nfor i in range(M):\n    name = input()\n    country_votes[get_country[name]] = country_votes.get(get_country[name],0) + 1\n    name_votes[name] = name_votes.get(name,0) + 1\n\nwin_country = None\nvotes = -float('inf')\nfor i,j in country_votes.items():\n    if(j>votes):\n        win_country = i\n        votes = j\n    elif(j==votes and i<win_country):\n        win_country = i\n\nwin_name = None\nvotes = -float('inf')\nfor i,j in name_votes.items():\n    if(j>votes):\n        win_name = i\n        votes = j\n    elif(j==votes and i<win_name):\n        win_name = i\n\nprint(win_country)\nprint(win_name)\n"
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
