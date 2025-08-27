import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 3\n3 5 7 1 6 2 8\n1 2 7\n') == '7 1 2\n'
    assert solve('4 4\n3 4 1 0\n0 1 7 9\n') == '1 0\n'
    assert solve('9 4\n9 8 7 6 5 4 3 2 1\n2 4 6 8\n') == '8 6 4 2\n'
    assert solve('10 5\n3 7 1 2 4 6 9 0 5 8\n4 3 0 7 9\n') == '3 7 4 9 0\n'
    assert solve('5 5\n1 2 3 4 5\n6 7 8 9 0\n') == '\n'
    assert solve('10 10\n1 2 3 4 5 6 7 8 9 0\n4 5 6 7 1 2 3 0 9 8\n') == '1 2 3 4 5 6 7 8 9 0\n'
    assert solve('1 1\n4\n4\n') == '4\n'
    assert solve('3 7\n6 3 4\n4 9 0 1 7 8 6\n') == '6 4\n'
    assert solve('10 1\n9 0 8 1 7 4 6 5 2 3\n0\n') == '0\n'
    assert solve('6 1\n4 2 7 3 1 8\n9\n') == '\n'
    assert solve('5 10\n6 0 3 8 1\n3 1 0 5 4 7 2 8 9 6\n') == '6 0 3 8 1\n'
    assert solve('8 2\n7 2 9 6 1 0 3 4\n6 3\n') == '6 3\n'
    assert solve('5 4\n7 0 1 4 9\n0 9 5 3\n') == '0 9\n'
    assert solve('10 1\n9 6 2 0 1 8 3 4 7 5\n6\n') == '6\n'
    assert solve('10 2\n7 1 0 2 4 6 5 9 3 8\n3 2\n') == '2 3\n'
    assert solve('5 9\n3 7 9 2 4\n3 8 4 5 9 6 1 0 2\n') == '3 9 2 4\n'
    assert solve('10 6\n7 1 2 3 8 0 6 4 5 9\n1 5 8 2 3 6\n') == '1 2 3 8 6 5\n'
    assert solve('8 2\n7 4 8 9 2 5 6 1\n6 4\n') == '4 6\n'
    assert solve('10 2\n1 0 3 5 8 9 4 7 6 2\n0 3\n') == '0 3\n'
    assert solve('7 6\n9 2 8 6 1 3 7\n4 2 0 3 1 8\n') == '2 8 1 3\n'
    print('OK')

if __name__ == '__main__':
    main()
