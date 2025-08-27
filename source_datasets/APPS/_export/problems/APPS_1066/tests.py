import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 3\n') == '5'
    assert solve('7 7\n') == '6'
    assert solve('7 1\n') == '1'
    assert solve('7 2\n') == '3'
    assert solve('8 5\n') == '2'
    assert solve('8 3\n') == '5'
    assert solve('8 4\n') == '7'
    assert solve('1000000000000 500000000001\n') == '2'
    assert solve('999999999997 499999999999\n') == '999999999997'
    assert solve('999999999999 999999999999\n') == '999999999998'
    assert solve('1000000000000 1\n') == '1'
    assert solve('999999999999 1\n') == '1'
    assert solve('1 1\n') == '1'
    assert solve('1000000000000 1000000000000\n') == '1000000000000'
    assert solve('1000000000000 500000000000\n') == '999999999999'
    assert solve('1000000000000 499999999999\n') == '999999999997'
    assert solve('999999999997 499999999998\n') == '999999999995'
    assert solve('619234238 556154835\n') == '493075432'
    assert solve('38151981 36650624\n') == '35149266'
    assert solve('680402465 442571217\n') == '204739968'
    print('OK')

if __name__ == '__main__':
    main()
