import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('114114\n') == 'YES\n'
    assert solve('1111\n') == 'YES\n'
    assert solve('441231\n') == 'NO\n'
    assert solve('1\n') == 'YES\n'
    assert solve('14\n') == 'YES\n'
    assert solve('114\n') == 'YES\n'
    assert solve('9\n') == 'NO\n'
    assert solve('414\n') == 'NO\n'
    assert solve('1000000000\n') == 'NO\n'
    assert solve('144144144\n') == 'YES\n'
    assert solve('1444\n') == 'NO\n'
    assert solve('11\n') == 'YES\n'
    assert solve('141414141\n') == 'YES\n'
    assert solve('11110111\n') == 'NO\n'
    assert solve('114114144\n') == 'YES\n'
    assert solve('444\n') == 'NO\n'
    assert solve('9999\n') == 'NO\n'
    assert solve('111444\n') == 'NO\n'
    assert solve('11114\n') == 'YES\n'
    assert solve('41111\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
