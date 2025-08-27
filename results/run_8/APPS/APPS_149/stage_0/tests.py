import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3 1 10\n') == '1\n'
    assert solve('3 5 10 22\n') == '8\n'
    assert solve('2 3 3 5\n') == '0\n'
    assert solve('2 2 1 10\n') == '1\n'
    assert solve('2 2 1 1000000\n') == '213568\n'
    assert solve('2 2 1 1000000000000000000\n') == '144115188075855871\n'
    assert solve('2 3 1 1000000\n') == '206415\n'
    assert solve('2 3 1 1000000000000000000\n') == '261485717957290893\n'
    assert solve('12345 54321 1 1000000\n') == '933334\n'
    assert solve('54321 12345 1 1000000000000000000\n') == '976614248345331214\n'
    assert solve('2 3 100000000 1000000000000\n') == '188286357653\n'
    assert solve('2 14 732028847861235712 732028847861235712\n') == '0\n'
    assert solve('14 2 732028847861235713 732028847861235713\n') == '1\n'
    assert solve('3 2 6 7\n') == '1\n'
    assert solve('16 5 821690667 821691481\n') == '815\n'
    assert solve('1000000000000000000 2 1 1000000000000000000\n') == '423539247696576511\n'
    assert solve('2 1000000000000000000 1000000000000000 1000000000000000000\n') == '423539247696576511\n'
    assert solve('2 2 1000000000000000000 1000000000000000000\n') == '1\n'
    assert solve('3 3 1 1\n') == '1\n'
    assert solve('2 3 626492297402423196 726555387600422608\n') == '100063090197999413\n'
    print('OK')

if __name__ == '__main__':
    main()
