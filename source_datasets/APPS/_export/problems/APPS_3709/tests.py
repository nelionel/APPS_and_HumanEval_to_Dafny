import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n1 0 1\n1 1 0\n1 0 0\n1 0 0\n1 0 0\n') == 'NO\n'
    assert solve('3 2\n1 0\n1 1\n0 1\n') == 'YES\n'
    assert solve('10 2\n1 0\n1 0\n0 0\n1 1\n0 0\n1 1\n0 0\n1 1\n0 1\n0 1\n') == 'YES\n'
    assert solve('10 3\n1 0 0\n0 1 1\n1 0 0\n0 1 0\n0 0 1\n1 0 1\n0 1 1\n1 0 0\n1 1 0\n0 0 0\n') == 'YES\n'
    assert solve('10 4\n1 0 1 0\n1 0 0 1\n1 1 0 1\n1 0 1 1\n1 1 0 1\n1 0 1 0\n0 0 0 0\n0 0 1 0\n1 0 1 0\n0 0 1 1\n') == 'YES\n'
    assert solve('2 2\n0 0\n1 0\n') == 'YES\n'
    assert solve('3 3\n1 0 1\n1 0 0\n1 1 1\n') == 'NO\n'
    assert solve('4 4\n0 0 0 0\n1 1 0 0\n1 1 1 1\n1 0 1 1\n') == 'YES\n'
    assert solve('4 1\n1\n1\n0\n0\n') == 'YES\n'
    assert solve('1 4\n0 0 0 0\n') == 'YES\n'
    assert solve('3 3\n0 0 1\n0 1 1\n1 0 0\n') == 'YES\n'
    assert solve('2 3\n0 0 1\n1 0 0\n') == 'YES\n'
    assert solve('1 1\n0\n') == 'YES\n'
    assert solve('2 4\n0 1 1 1\n1 0 0 0\n') == 'YES\n'
    assert solve('2 4\n1 0 1 0\n0 1 0 1\n') == 'YES\n'
    assert solve('2 4\n1 0 0 0\n0 0 0 1\n') == 'YES\n'
    assert solve('2 3\n0 1 0\n0 0 1\n') == 'YES\n'
    assert solve('3 4\n1 0 1 0\n0 1 0 1\n1 1 1 1\n') == 'YES\n'
    assert solve('3 4\n0 0 1 1\n1 1 1 0\n1 1 0 1\n') == 'NO\n'
    assert solve('4 4\n0 0 0 1\n0 0 0 1\n0 0 1 0\n0 0 1 0\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
