import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n1 1\n0 1\n') == 'YES\n00\n10\n'
    assert solve('3 4\n0 0 0 1\n0 0 0 0\n1 1 1 1\n') == 'YES\n010\n0000\n'
    assert solve('3 3\n0 0 0\n1 0 1\n1 1 0\n') == 'NO\n'
    assert solve('4 5\n0 1 1 1 1\n1 1 1 1 1\n1 1 1 1 1\n1 1 1 1 1\n') == 'YES\n0000\n00000\n'
    assert solve('2 2\n0 1\n1 1\n') == 'YES\n00\n00\n'
    assert solve('1 1\n0\n') == 'YES\n0\n1\n'
    assert solve('1 2\n0 1\n') == 'YES\n0\n10\n'
    assert solve('1 2\n0 0\n') == 'YES\n0\n11\n'
    assert solve('1 3\n0 1 1\n') == 'YES\n0\n100\n'
    assert solve('1 3\n1 0 1\n') == 'YES\n0\n010\n'
    assert solve('2 1\n0\n1\n') == 'YES\n01\n1\n'
    assert solve('2 1\n1\n1\n') == 'YES\n00\n0\n'
    assert solve('2 1\n0\n0\n') == 'YES\n00\n1\n'
    assert solve('2 2\n1 0\n1 0\n') == 'YES\n00\n01\n'
    assert solve('2 2\n0 1\n0 0\n') == 'YES\n01\n00\n'
    assert solve('2 2\n0 0\n0 0\n') == 'YES\n00\n11\n'
    assert solve('2 2\n1 1\n1 0\n') == 'YES\n01\n10\n'
    assert solve('2 2\n1 1\n1 1\n') == 'YES\n00\n00\n'
    assert solve('2 3\n0 1 0\n0 1 0\n') == 'YES\n00\n101\n'
    assert solve('2 3\n0 0 1\n0 1 0\n') == 'YES\n01\n010\n'
    print('OK')

if __name__ == '__main__':
    main()
