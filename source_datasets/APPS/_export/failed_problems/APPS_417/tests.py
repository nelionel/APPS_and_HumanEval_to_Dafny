import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4 2\n') == '8\n'
    assert solve('2 3 -3\n') == '2\n'
    assert solve('100 14 20\n') == '49805\n'
    assert solve('17 3 -4\n') == '494\n'
    assert solve('7 5 5\n') == '29\n'
    assert solve('2 -5 -3\n') == '4\n'
    assert solve('2 -7 5\n') == '4\n'
    assert solve('3 0 -9\n') == '4\n'
    assert solve('8 6 0\n') == '9\n'
    assert solve('8 6 -4\n') == '41\n'
    assert solve('15 6 4\n') == '248\n'
    assert solve('16 8 -4\n') == '95\n'
    assert solve('13 -9 -10\n') == '378\n'
    assert solve('17 10 -3\n') == '283\n'
    assert solve('10 2 10\n') == '176\n'
    assert solve('5 4 2\n') == '19\n'
    assert solve('12 9 -2\n') == '75\n'
    assert solve('19 4 2\n') == '208\n'
    assert solve('11 3 -6\n') == '102\n'
    assert solve('12 11 4\n') == '299\n'
    print('OK')

if __name__ == '__main__':
    main()
