import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 0 0 1\n0 1 0 0\n0 0 1 0\n0 0 0 1\n') == 'YES\n'
    assert solve('0 1 1 0\n1 0 1 0\n1 1 0 0\n0 0 0 1\n') == 'NO\n'
    assert solve('1 0 0 0\n0 0 0 1\n0 0 0 0\n1 0 1 0\n') == 'NO\n'
    assert solve('0 0 0 0\n0 0 0 1\n0 0 0 1\n0 0 0 1\n') == 'NO\n'
    assert solve('1 1 1 0\n0 1 0 1\n1 1 1 0\n1 1 1 1\n') == 'YES\n'
    assert solve('0 1 1 0\n0 1 0 0\n1 0 0 1\n1 0 0 0\n') == 'YES\n'
    assert solve('1 0 0 0\n0 1 0 0\n1 1 0 0\n0 1 1 0\n') == 'NO\n'
    assert solve('0 0 0 0\n0 1 0 1\n1 0 1 1\n1 1 1 0\n') == 'YES\n'
    assert solve('1 1 0 0\n0 1 0 1\n1 1 1 0\n0 0 1 1\n') == 'YES\n'
    assert solve('0 1 0 0\n0 0 0 0\n1 0 0 0\n0 0 0 1\n') == 'NO\n'
    assert solve('0 0 1 0\n0 0 0 0\n1 1 0 0\n0 0 0 1\n') == 'NO\n'
    assert solve('0 0 1 0\n0 1 0 1\n1 0 1 0\n0 0 1 0\n') == 'YES\n'
    assert solve('1 1 1 0\n0 1 0 1\n1 1 1 1\n0 0 0 1\n') == 'YES\n'
    assert solve('0 0 1 0\n0 0 0 0\n0 0 0 1\n0 0 0 1\n') == 'NO\n'
    assert solve('0 0 0 0\n0 0 0 1\n0 0 0 1\n0 0 0 1\n') == 'NO\n'
    assert solve('0 0 0 0\n0 1 0 1\n1 0 1 1\n0 0 0 1\n') == 'YES\n'
    assert solve('1 1 0 0\n0 1 0 0\n1 1 1 0\n1 0 1 0\n') == 'NO\n'
    assert solve('0 0 0 0\n0 0 0 0\n0 0 0 1\n0 0 0 1\n') == 'NO\n'
    assert solve('1 0 1 0\n1 1 0 0\n1 1 0 0\n0 0 0 0\n') == 'NO\n'
    assert solve('0 0 1 0\n1 1 0 0\n1 0 1 0\n1 0 0 0\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
