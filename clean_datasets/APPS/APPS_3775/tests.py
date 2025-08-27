import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n1 2 3 4\n1 5 3 4\n') == '1\n'
    assert solve('2 2\n1 2 3 4\n1 5 6 4\n') == '0\n'
    assert solve('2 3\n1 2 4 5\n1 2 1 3 2 3\n') == '-1\n'
    assert solve('2 1\n1 2 1 3\n1 2\n') == '1\n'
    assert solve('4 4\n1 2 3 4 5 6 7 8\n2 3 4 5 6 7 8 1\n') == '-1\n'
    assert solve('3 3\n1 2 5 6 7 8\n2 3 4 5 8 9\n') == '0\n'
    assert solve('4 3\n1 2 4 5 6 7 8 9\n1 2 8 9 3 1\n') == '1\n'
    assert solve('3 4\n2 1 8 9 3 1\n1 2 4 5 6 7 8 9\n') == '1\n'
    assert solve('3 8\n8 9 8 5 9 2\n8 4 8 3 2 6 4 2 4 3 3 7 3 6 1 6\n') == '0\n'
    assert solve('9 1\n3 4 3 2 3 7 3 5 9 4 1 9 6 4 5 2 7 6\n8 3\n') == '3\n'
    assert solve('5 6\n4 7 7 3 4 3 9 4 3 9\n7 5 7 8 1 7 7 2 6 2 1 2\n') == '7\n'
    assert solve('7 3\n2 6 6 7 6 4 6 1 9 6 7 4 1 9\n6 5 3 6 6 8\n') == '6\n'
    assert solve('9 2\n9 6 1 6 2 5 7 3 8 1 7 2 9 1 2 8 3 8\n6 4 4 5\n') == '0\n'
    assert solve('5 6\n1 7 5 6 6 9 3 6 1 9\n2 7 2 5 8 5 4 8 4 2 8 2\n') == '0\n'
    assert solve('3 9\n9 7 9 2 7 2\n9 8 1 9 3 9 6 3 8 6 4 6 1 3 5 4 5 3\n') == '9\n'
    assert solve('9 4\n2 8 8 9 8 1 9 2 5 9 3 5 3 2 5 2 9 1\n8 4 8 7 6 8 4 7\n') == '8\n'
    assert solve('1 12\n6 8\n8 4 8 2 5 8 9 8 8 3 8 7 8 1 1 3 1 9 4 3 7 3 5 7\n') == '8\n'
    assert solve('12 12\n7 6 3 8 8 4 4 7 1 9 9 5 7 5 4 9 8 6 2 7 7 3 3 6\n9 1 2 4 9 8 5 3 6 7 3 8 2 7 5 9 6 4 3 1 2 6 1 4\n') == '-1\n'
    assert solve('12 12\n1 6 2 6 8 3 6 4 4 8 7 2 7 5 9 4 2 4 9 5 8 5 3 6\n2 8 6 9 2 6 7 4 6 5 6 3 5 8 7 8 7 1 1 9 9 7 7 3\n') == '-1\n'
    assert solve('12 12\n6 7 5 4 7 8 2 9 8 5 3 5 1 6 7 3 7 9 5 7 1 8 6 8\n6 4 2 1 7 8 1 6 8 5 9 8 1 5 7 2 5 9 6 3 9 2 9 4\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
