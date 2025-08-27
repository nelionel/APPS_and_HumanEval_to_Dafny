import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 6 4 5\n') == 'YES\n'
    assert solve('8 6 4 6\n') == 'NO\n'
    assert solve('10 3 11 4\n') == 'NO\n'
    assert solve('4 2 1 4\n') == 'YES\n'
    assert solve('28 17 16 26\n') == 'NO\n'
    assert solve('60 69 9 438\n') == 'NO\n'
    assert solve('599 97 54 992\n') == 'YES\n'
    assert solve('11 22 18 17\n') == 'NO\n'
    assert solve('1 13 22 11\n') == 'NO\n'
    assert solve('1 1 1 1\n') == 'NO\n'
    assert solve('3 1 1 1\n') == 'YES\n'
    assert solve('1000 1000 1000 1000\n') == 'NO\n'
    assert solve('1000 1000 1 1\n') == 'YES\n'
    assert solve('1000 1000 1 400\n') == 'YES\n'
    assert solve('1000 1000 1 1000\n') == 'YES\n'
    assert solve('1000 1000 1 999\n') == 'YES\n'
    assert solve('53 11 3 166\n') == 'YES\n'
    assert solve('313 2 3 385\n') == 'NO\n'
    assert solve('214 9 9 412\n') == 'NO\n'
    assert solve('349 9 5 268\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
