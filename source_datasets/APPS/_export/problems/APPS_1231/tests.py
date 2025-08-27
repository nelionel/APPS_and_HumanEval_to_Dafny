import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\n') == 'YES\n'
    assert solve('3 1\n') == 'NO\n'
    assert solve('5 4\n') == 'YES\n'
    assert solve('9 9\n') == 'YES\n'
    assert solve('85 95\n') == 'NO\n'
    assert solve('0 1\n') == 'YES\n'
    assert solve('89 25\n') == 'NO\n'
    assert solve('74 73\n') == 'YES\n'
    assert solve('62 39\n') == 'NO\n'
    assert solve('57 57\n') == 'YES\n'
    assert solve('100 99\n') == 'YES\n'
    assert solve('0 0\n') == 'NO\n'
    assert solve('98 100\n') == 'NO\n'
    assert solve('99 100\n') == 'YES\n'
    assert solve('1 0\n') == 'YES\n'
    assert solve('100 0\n') == 'NO\n'
    assert solve('0 100\n') == 'NO\n'
    assert solve('100 98\n') == 'NO\n'
    assert solve('100 100\n') == 'YES\n'
    assert solve('0 5\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
