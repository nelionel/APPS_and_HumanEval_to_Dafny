import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 1 4 3 2\n') == 'YES\n'
    assert solve('10 2 1 9 10\n') == 'NO\n'
    assert solve('4 3 4 2 1\n') == 'NO\n'
    assert solve('100 2 97 84 89\n') == 'YES\n'
    assert solve('100 43 55 42 15\n') == 'NO\n'
    assert solve('47 15 45 28 38\n') == 'YES\n'
    assert solve('17 14 2 12 10\n') == 'NO\n'
    assert solve('82 9 11 15 79\n') == 'NO\n'
    assert solve('53 10 34 1 48\n') == 'NO\n'
    assert solve('55 55 27 45 50\n') == 'NO\n'
    assert solve('33 15 6 1 3\n') == 'NO\n'
    assert solve('45 26 22 39 10\n') == 'YES\n'
    assert solve('5 3 2 4 1\n') == 'YES\n'
    assert solve('20 19 10 17 8\n') == 'YES\n'
    assert solve('100 26 63 60 23\n') == 'YES\n'
    assert solve('7 2 5 6 3\n') == 'YES\n'
    assert solve('50 22 39 33 9\n') == 'NO\n'
    assert solve('50 40 10 4 34\n') == 'YES\n'
    assert solve('5 3 1 2 4\n') == 'YES\n'
    assert solve('4 1 2 3 4\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
