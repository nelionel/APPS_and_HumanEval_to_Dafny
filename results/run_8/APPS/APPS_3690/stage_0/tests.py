import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('12 30 45 3 11\n') == 'NO\n'
    assert solve('12 0 1 12 1\n') == 'YES\n'
    assert solve('3 47 0 4 9\n') == 'YES\n'
    assert solve('10 22 59 6 10\n') == 'YES\n'
    assert solve('3 1 13 12 3\n') == 'NO\n'
    assert solve('11 19 28 9 10\n') == 'YES\n'
    assert solve('9 38 22 6 1\n') == 'NO\n'
    assert solve('5 41 11 5 8\n') == 'NO\n'
    assert solve('11 2 53 10 4\n') == 'YES\n'
    assert solve('9 41 17 10 1\n') == 'YES\n'
    assert solve('6 54 48 12 6\n') == 'YES\n'
    assert solve('12 55 9 5 1\n') == 'NO\n'
    assert solve('8 55 35 9 3\n') == 'NO\n'
    assert solve('3 21 34 3 10\n') == 'YES\n'
    assert solve('2 52 1 12 3\n') == 'NO\n'
    assert solve('7 17 11 1 7\n') == 'NO\n'
    assert solve('11 6 37 6 4\n') == 'YES\n'
    assert solve('9 6 22 8 1\n') == 'NO\n'
    assert solve('3 10 5 5 9\n') == 'YES\n'
    assert solve('7 12 22 11 2\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
