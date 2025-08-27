import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 12 2\n') == '2\n'
    assert solve('100 50 4\n') == '5\n'
    assert solve('1 1 1\n') == '1\n'
    assert solve('100 100 1\n') == '100\n'
    assert solve('16 16 4\n') == '2\n'
    assert solve('16 16 3\n') == '4\n'
    assert solve('96 96 12\n') == '1\n'
    assert solve('60 60 11\n') == '2\n'
    assert solve('55 89 1\n') == '1\n'
    assert solve('90 54 2\n') == '9\n'
    assert solve('48 72 5\n') == '4\n'
    assert solve('93 31 1\n') == '31\n'
    assert solve('75 50 3\n') == '1\n'
    assert solve('36 72 7\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
