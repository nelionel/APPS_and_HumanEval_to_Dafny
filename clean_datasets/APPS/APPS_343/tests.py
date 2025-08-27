import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3 5 18 4\n3 5 4\n') == '4 1\n'
    assert solve('5 3 5 16 4\n5 5 5\n') == '-1\n'
    assert solve('5 3 5 17 4\n5 5 5\n') == '1 1\n'
    assert solve('5 3 5 12 1\n5 5 1\n') == '-1\n'
    assert solve('5 3 5 13 1\n5 5 1\n') == '1 1\n'
    assert solve('7 4 5 26 5\n5 2 4 5\n') == '-1\n'
    assert solve('7 4 5 27 5\n5 2 4 5\n') == '5 5 1\n'
    assert solve('1 0 1000 999 1000\n\n') == '-1\n'
    assert solve('1 0 1000 1000 1000\n\n') == '1000\n'
    assert solve('1 0 1000 1000 999\n\n') == '999\n'
    assert solve('5 3 5 25 4\n3 3 3\n') == '-1\n'
    assert solve('7 4 5 25 5\n5 5 4 5\n') == '-1\n'
    assert solve('7 4 5 26 5\n5 5 4 5\n') == '5 1 1\n'
    assert solve('7 4 5 26 5\n5 5 4 5\n') == '5 1 1\n'
    assert solve('5 3 5 17 4\n3 3 4\n') == '-1\n'
    assert solve('5 3 5 18 4\n3 3 4\n') == '4 4\n'
    assert solve('5 3 5 5 1\n1 1 2\n') == '-1\n'
    assert solve('5 3 5 6 1\n1 1 2\n') == '1 1\n'
    assert solve('3 0 2 3 1\n\n') == '1 1 1\n'
    assert solve('3 0 2 4 2\n\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
