import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3 2 4\n') == '5\n'
    assert solve('6 3 1 3\n') == '1\n'
    assert solve('5 2 1 5\n') == '0\n'
    assert solve('100 1 1 99\n') == '99\n'
    assert solve('100 50 1 99\n') == '50\n'
    assert solve('100 99 1 99\n') == '1\n'
    assert solve('100 100 1 99\n') == '2\n'
    assert solve('100 50 2 100\n') == '49\n'
    assert solve('100 1 100 100\n') == '100\n'
    assert solve('100 50 50 50\n') == '2\n'
    assert solve('6 4 2 5\n') == '6\n'
    assert solve('100 5 2 50\n') == '53\n'
    assert solve('10 7 3 9\n') == '10\n'
    assert solve('7 4 2 5\n') == '6\n'
    assert solve('43 16 2 18\n') == '20\n'
    assert solve('100 50 2 51\n') == '52\n'
    assert solve('6 5 2 4\n') == '5\n'
    assert solve('10 5 2 7\n') == '9\n'
    assert solve('10 10 2 9\n') == '10\n'
    assert solve('10 7 3 7\n') == '6\n'
    print('OK')

if __name__ == '__main__':
    main()
