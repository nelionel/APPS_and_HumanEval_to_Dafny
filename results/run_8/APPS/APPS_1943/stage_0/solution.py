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
        _SRC = "import functools\nn = int(input())\n\nprops = []\ndef preproc(a):\n    return float(a)/100.\n\nfor i in range(pow(2,n)):\n    props.append(list(map(preproc, input().split())))\n\nwining_props = []  # list of lists. First index -- number of round, second -- num of team, value -- prop of wining\n\nwining_props_first_round = []\nfor i in range(0, (2 ** n), 2):\n    # i, and i+1 teams playing\n    wining_prop_for_i = props[i][i + 1]\n    wining_props_first_round.append(wining_prop_for_i)\n    wining_props_first_round.append(1. - wining_prop_for_i)\n\nwining_props.append(wining_props_first_round)\nassert len(wining_props_first_round) == len(props)\n\nfor round_num in range(2, n + 1):\n    # calculate propabilitys for winning in i round for each team\n    # prop of winning in i round = prop of winning prev round + mo of win this one\n    # mo win this = for each team we can meet prop of them wining prev * prop we win them\n    # each team we can meet on round i  = all teems // 2^i == we//2^i\n    this_round_wining_props = []\n    for team_num in range(2 ** n):\n        t = team_num // (2 ** round_num) * (2 ** (round_num))\n        teams_we_meet_this_round = [t + x for x in range(2 ** round_num)]\n        t = team_num // (2 ** (round_num-1)) * (2 ** (round_num-1))\n        teams_we_meet_prev_round = [t + x for x in range(2 ** (round_num-1))]\n        for tt in teams_we_meet_prev_round:\n            teams_we_meet_this_round.remove(tt)\n\n        this_team_wining_props = wining_props[round_num - 2][team_num]  # -2 cause numeration\n\n        chances_win_i_team = []\n        for tm in teams_we_meet_this_round:\n            # chances we meet them * chances we win\n            chances_win_i_team.append(wining_props[round_num - 2][tm] * props[team_num][tm])\n\n        mo_win_this_round = sum(chances_win_i_team)\n\n        this_team_wining_props *= mo_win_this_round\n\n        this_round_wining_props.append(this_team_wining_props)\n\n    #assert 0.99 < sum(this_round_wining_props) < 1.01\n    wining_props.append(this_round_wining_props)\n\n# now we got props of each win on each round. Lets bet on most propable winer and calculate revenue\n\n#from left to right-1 is playing\n@functools.lru_cache(maxsize=None)\ndef revenue(round_num, teams_left, teams_right, winner=-1):\n    split = ((teams_left + teams_right) // 2)\n\n    # let the strongest team win, we bet, and calculate to the bottom\n    if round_num == 1:\n        return wining_props[0][winner] if winner != -1 else max(wining_props[0][teams_left:teams_right])\n\n    if winner == -1:\n        results = []\n        for winner in range(teams_left, teams_right):\n            winner_prop = wining_props[round_num - 1][winner]\n\n            if winner >= split:\n                res = sum(\n                    [revenue(round_num - 1, teams_left, split), revenue(round_num - 1, split, teams_right, winner),\n                     winner_prop * (2 ** (round_num - 1))])\n            else:\n                res = sum(\n                    [revenue(round_num - 1, teams_left, split, winner), revenue(round_num - 1, split, teams_right),\n                     winner_prop * (2 ** (round_num - 1))])\n            results.append(res)\n\n        return max(results)\n\n    else:\n        winner_prop = wining_props[round_num - 1][winner]\n\n        if winner >= split:\n            res = sum(\n                [revenue(round_num - 1, teams_left, split), revenue(round_num - 1, split, teams_right, winner),\n                 winner_prop * (2 ** (round_num - 1))])\n        else:\n            res = sum(\n                [revenue(round_num - 1, teams_left, split, winner), revenue(round_num - 1, split, teams_right),\n                 winner_prop * (2 ** (round_num - 1))])\n\n        return res\n\nprint(revenue(n, 0, (2 ** n)))\n"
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
