import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 7 11 5\n') == 'YES\n'
    assert solve('7 3 2 5\n') == 'NO\n'
    assert solve('3 14 36 53\n') == 'YES\n'
    assert solve('30 74 41 63\n') == 'YES\n'
    assert solve('92 69 83 97\n') == 'NO\n'
    assert solve('26 52 7 19\n') == 'YES\n'
    assert solve('72 52 62 62\n') == 'YES\n'
    assert solve('1 1 1 1\n') == 'YES\n'
    assert solve('70 100 10 86\n') == 'NO\n'
    assert solve('14 10 18 24\n') == 'NO\n'
    assert solve('20 14 37 71\n') == 'YES\n'
    assert solve('1 1 2 1\n') == 'NO\n'
    assert solve('2 4 1 1\n') == 'YES\n'
    assert solve('34 11 84 39\n') == 'YES\n'
    assert solve('76 97 99 74\n') == 'YES\n'
    assert solve('44 58 90 53\n') == 'NO\n'
    assert solve('18 88 18 18\n') == 'NO\n'
    assert solve('48 14 3 31\n') == 'YES\n'
    assert solve('72 96 2 26\n') == 'YES\n'
    assert solve('69 7 44 30\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
