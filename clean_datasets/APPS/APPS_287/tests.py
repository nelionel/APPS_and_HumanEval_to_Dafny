import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3\n') == '1 3\n'
    assert solve('10 1\n') == '1 2\n'
    assert solve('10 9\n') == '1 1\n'
    assert solve('8 0\n') == '0 0\n'
    assert solve('8 8\n') == '0 0\n'
    assert solve('966871928 890926970\n') == '1 75944958\n'
    assert solve('20 2\n') == '1 4\n'
    assert solve('1 0\n') == '0 0\n'
    assert solve('1 1\n') == '0 0\n'
    assert solve('2 0\n') == '0 0\n'
    assert solve('2 1\n') == '1 1\n'
    assert solve('2 2\n') == '0 0\n'
    assert solve('7 2\n') == '1 4\n'
    assert solve('8 3\n') == '1 5\n'
    assert solve('9 4\n') == '1 5\n'
    assert solve('10 3\n') == '1 6\n'
    assert solve('10 4\n') == '1 6\n'
    assert solve('10 5\n') == '1 5\n'
    assert solve('1000 1000\n') == '0 0\n'
    assert solve('1000 333\n') == '1 666\n'
    print('OK')

if __name__ == '__main__':
    main()
