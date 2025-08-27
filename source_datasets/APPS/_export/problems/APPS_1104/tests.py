import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n3 3 2\n1 2 0\n') == 'YES\n1 3 2 0 '
    assert solve('3\n1 3\n3 2\n') == 'NO'
    assert solve('2\n0\n0\n') == 'YES\n0 0 '
    assert solve('2\n1\n0\n') == 'YES\n0 1 '
    assert solve('2\n2\n0\n') == 'YES\n0 2 '
    assert solve('2\n3\n0\n') == 'YES\n0 3 '
    assert solve('10\n3 3 3 3 3 1 3 3 2\n2 3 0 0 0 0 1 2 0\n') == 'YES\n2 3 3 0 3 0 1 3 2 0 '
    assert solve('50\n3 3 2 3 3 1 1 3 3 3 1 2 2 1 1 1 0 1 3 2 2 0 0 2 3 3 3 3 3 2 3 3 0 1 1 3 3 3 3 3 1 3 3 3 3 3 3 3 3\n1 0 2 2 1 1 1 1 3 1 0 0 0 0 1 0 0 0 0 2 0 0 0 0 2 0 0 1 0 0 0 0 0 0 0 0 3 1 1 1 1 0 2 1 1 2 0 1 2\n') == 'YES\n3 1 2 2 3 1 1 1 3 3 1 0 2 0 1 1 0 0 1 2 2 0 0 0 2 3 0 3 1 2 0 3 0 0 1 0 3 3 1 3 1 1 2 3 1 3 2 1 3 2 '
    assert solve('10\n2 3 3 0 3 0 1 3 2\n0 2 3 1 0 1 3 3 0\n') == 'NO'
    assert solve('50\n3 1 2 2 3 1 1 1 3 3 1 0 2 0 1 1 0 0 1 2 2 0 0 0 2 3 0 3 1 2 0 3 0 0 1 0 3 3 1 3 1 1 2 3 1 3 2 1 3\n2 1 1 1 1 0 2 2 0 1 2 3 0 1 0 1 1 1 0 0 3 1 3 3 1 0 0 1 1 2 0 2 1 1 2 0 0 0 0 2 3 3 0 1 1 1 0 2 0\n') == 'NO'
    assert solve('100\n2 2 2 2 3 3 3 3 3 3 1 3 3 2 3 3 0 3 3 3 2 3 3 3 3 1 3 3 3 3 3 3 3 1 1 2 2 2 2 2 1 3 3 2 2 1 3 3 3 2 3 3 3 1 1 2 3 1 0 0 1 3 3 3 1 3 2 2 2 2 3 3 2 2 2 3 3 2 2 3 1 1 1 1 3 3 3 3 3 3 3 3 3 3 3 2 3 3 3\n0 0 0 2 2 1 0 0 0 0 0 0 2 2 2 0 0 0 3 2 2 2 2 2 1 1 1 3 3 1 0 2 1 1 0 0 2 2 2 0 0 1 2 2 0 0 0 2 0 0 2 2 0 1 0 0 0 0 0 0 0 1 3 1 1 0 2 2 2 2 2 2 2 0 0 2 2 0 0 0 1 0 0 1 0 2 3 3 2 2 3 2 2 3 2 2 2 1 0\n') == 'YES\n0 2 0 2 2 3 1 2 1 2 1 0 3 2 2 3 0 0 3 3 2 2 3 2 3 1 1 3 3 3 1 2 3 1 1 0 2 2 2 2 0 1 3 2 2 0 1 2 3 0 2 3 2 1 1 0 2 1 0 0 0 1 3 3 1 1 2 2 2 2 2 3 2 2 0 2 3 2 0 2 1 1 0 1 1 2 3 3 3 2 3 3 2 3 3 2 2 3 1 2 '
    assert solve('100\n0 2 0 2 2 3 1 2 1 2 1 0 3 2 2 3 0 0 3 3 2 2 3 2 3 1 1 3 3 3 1 2 3 1 1 0 2 2 2 2 0 1 3 2 2 0 1 2 3 0 2 3 2 1 1 0 2 1 0 0 0 1 3 3 1 1 2 2 2 2 2 3 2 2 0 2 3 2 0 2 1 1 0 1 1 2 3 3 3 2 3 3 2 3 3 2 2 3 1\n2 1 3 1 1 3 0 0 3 0 1 3 3 2 3 1 3 0 0 0 3 0 0 1 3 2 0 3 2 3 1 0 3 3 1 0 0 3 3 0 1 0 2 0 2 2 2 2 3 2 3 1 1 0 0 2 0 1 1 2 3 3 2 2 1 0 1 2 0 3 3 3 1 3 0 1 2 2 3 1 0 3 3 0 0 0 1 2 2 0 0 1 1 2 3 3 1 1 2\n') == 'NO'
    assert solve('2\n0\n1\n') == 'NO'
    assert solve('2\n1\n1\n') == 'YES\n1 1 '
    assert solve('2\n2\n1\n') == 'NO'
    assert solve('2\n3\n1\n') == 'YES\n1 3 '
    assert solve('2\n0\n2\n') == 'NO'
    assert solve('2\n1\n2\n') == 'NO'
    assert solve('2\n2\n2\n') == 'YES\n2 2 '
    assert solve('2\n3\n2\n') == 'YES\n2 3 '
    print('OK')

if __name__ == '__main__':
    main()
