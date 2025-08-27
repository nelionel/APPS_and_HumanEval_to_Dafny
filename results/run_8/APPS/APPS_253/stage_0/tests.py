import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 3\n') == 'YES\n'
    assert solve('4 2 3\n') == 'NO\n'
    assert solve('1499 1498 1500\n') == 'NO\n'
    assert solve('1500 1500 1500\n') == 'NO\n'
    assert solve('100 4 1\n') == 'YES\n'
    assert solve('4 2 4\n') == 'YES\n'
    assert solve('3 3 3\n') == 'YES\n'
    assert solve('2 3 6\n') == 'NO\n'
    assert solve('2 3 3\n') == 'NO\n'
    assert solve('4 4 2\n') == 'YES\n'
    assert solve('1 1 1\n') == 'YES\n'
    assert solve('2 11 2\n') == 'YES\n'
    assert solve('4 4 4\n') == 'NO\n'
    assert solve('4 4 5\n') == 'NO\n'
    assert solve('3 3 2\n') == 'NO\n'
    assert solve('3 6 6\n') == 'NO\n'
    assert solve('2 3 2\n') == 'YES\n'
    assert solve('1 1 3\n') == 'YES\n'
    assert solve('3 3 4\n') == 'NO\n'
    assert solve('2 4 4\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
