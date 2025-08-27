import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 9\n') == '1\n'
    assert solve('38 11\n') == '3\n'
    assert solve('5 2\n') == '3\n'
    assert solve('5 10\n') == '1\n'
    assert solve('1000000000000000000 1000000000000\n') == '20833333333333332\n'
    assert solve('1000000000000000000 999999999989\n') == '1000000\n'
    assert solve('1000000000000000000 97\n') == '10416666666666661\n'
    assert solve('62 45\n') == '14\n'
    assert solve('25 48\n') == '5\n'
    assert solve('594703138034372316 960179812013\n') == '19200359\n'
    assert solve('1 2\n') == '0\n'
    assert solve('2 2\n') == '1\n'
    assert solve('7 10080\n') == '0\n'
    assert solve('8 10080\n') == '1\n'
    assert solve('57 10080\n') == '9\n'
    assert solve('9 10080\n') == '1\n'
    assert solve('14 10080\n') == '2\n'
    assert solve('1000000000000000000 2\n') == '999999999999999976\n'
    assert solve('1000000000000000000 7\n') == '166666666666666656\n'
    assert solve('1000000000000000000 285311670611\n') == '9090909090909090\n'
    print('OK')

if __name__ == '__main__':
    main()
