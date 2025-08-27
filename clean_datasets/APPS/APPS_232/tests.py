import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n1 1 2 2 1\n1 2\n') == 'YES\n'
    assert solve('1 1\n1\n1\n') == 'YES\n'
    assert solve('2 1\n1 1\n1\n') == 'YES\n'
    assert solve('2 1\n1 1\n2\n') == 'YES\n'
    assert solve('2 2\n1 2\n1 1\n') == 'YES\n'
    assert solve('3 3\n1 1 3\n0 1 2\n') == 'NO\n'
    assert solve('4 4\n2 3 3 2\n0 0 1 0\n') == 'YES\n'
    assert solve('2 2\n2 2\n0 2\n') == 'YES\n'
    assert solve('3 3\n1 1 3\n0 1 1\n') == 'NO\n'
    assert solve('4 4\n2 4 4 3\n1 1 1 1\n') == 'NO\n'
    assert solve('2 2\n2 1\n0 1\n') == 'YES\n'
    assert solve('3 3\n3 1 1\n1 1 1\n') == 'NO\n'
    assert solve('4 4\n1 3 1 4\n1 0 0 1\n') == 'YES\n'
    assert solve('2 2\n2 1\n1 0\n') == 'YES\n'
    assert solve('3 3\n3 1 1\n2 0 0\n') == 'YES\n'
    assert solve('4 4\n4 4 2 2\n1 1 1 1\n') == 'NO\n'
    assert solve('2 2\n1 2\n0 2\n') == 'NO\n'
    assert solve('3 3\n3 2 3\n0 2 1\n') == 'NO\n'
    assert solve('4 4\n1 2 4 2\n0 0 1 0\n') == 'NO\n'
    assert solve('2 2\n2 1\n1 1\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
