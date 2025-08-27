import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('20 2\n9 19\n') == '82\n'
    assert solve('2 1\n16 12\n') == '-1\n'
    assert solve('39 52\n88 78\n') == '1222\n'
    assert solve('59 96\n34 48\n') == '1748\n'
    assert solve('87 37\n91 29\n') == '211\n'
    assert solve('11 81\n49 7\n') == '301\n'
    assert solve('39 21\n95 89\n') == '3414\n'
    assert solve('59 70\n48 54\n') == '1014\n'
    assert solve('87 22\n98 32\n') == '718\n'
    assert solve('15 63\n51 13\n') == '-1\n'
    assert solve('39 7\n97 91\n') == '1255\n'
    assert solve('18 18\n71 71\n') == '1278\n'
    assert solve('46 71\n16 49\n') == '209\n'
    assert solve('70 11\n74 27\n') == '2321\n'
    assert solve('94 55\n20 96\n') == '-1\n'
    assert solve('18 4\n77 78\n') == '1156\n'
    assert solve('46 44\n23 55\n') == '-1\n'
    assert solve('74 88\n77 37\n') == '1346\n'
    assert solve('94 37\n34 7\n') == '789\n'
    assert solve('22 81\n80 88\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
