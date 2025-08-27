import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n0 2 0\n') == '1\n'
    assert solve('5\n4 2 3 0 1\n') == '3\n'
    assert solve('7\n0 3 1 0 5 2 6\n') == '2\n'
    assert solve('1\n0\n') == '0\n'
    assert solve('2\n0 1\n') == '0\n'
    assert solve('10\n0 0 0 0 0 0 0 0 0 0\n') == '0\n'
    assert solve('3\n0 2 1\n') == '1\n'
    assert solve('10\n7 1 9 3 5 8 6 0 2 4\n') == '9\n'
    assert solve('10\n1 3 5 7 9 8 6 4 2 0\n') == '9\n'
    assert solve('10\n5 0 0 1 3 2 2 2 5 7\n') == '1\n'
    assert solve('10\n8 6 5 3 9 7 1 4 2 0\n') == '8\n'
    assert solve('10\n1 2 4 5 0 1 3 7 1 4\n') == '2\n'
    assert solve('10\n3 4 8 9 5 1 2 0 6 7\n') == '6\n'
    assert solve('10\n2 2 0 0 6 2 9 0 2 0\n') == '2\n'
    assert solve('10\n1 7 5 3 2 6 0 8 4 9\n') == '8\n'
    assert solve('9\n1 3 8 6 2 4 5 0 7\n') == '7\n'
    assert solve('9\n1 3 5 7 8 6 4 2 0\n') == '8\n'
    assert solve('9\n2 4 3 1 3 0 5 4 3\n') == '3\n'
    assert solve('9\n3 5 6 8 7 0 4 2 1\n') == '5\n'
    assert solve('9\n2 0 8 1 0 3 0 5 3\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
