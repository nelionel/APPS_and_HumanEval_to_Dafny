import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('12 1 5 10\n3 5 6 7 8 9 5 1 1 1 1 5\n') == '3\n'
    assert solve('3 2 1 2\n6 2 2\n') == '0\n'
    assert solve('3 2 1 2\n3 1 2\n') == '6\n'
    assert solve('3 2 1 2\n6 3 2\n') == '3\n'
    assert solve('3 2 1 2\n3 6 3\n') == '6\n'
    assert solve('3 2 0 2\n3 3 9\n') == '0\n'
    assert solve('3 2 0 2\n4 5 1\n') == '3\n'
    assert solve('3 2 0 2\n1 3 2\n') == '3\n'
    assert solve('3 2 1 2\n5 9 3\n') == '9\n'
    assert solve('3 2 1 2\n7 2 4\n') == '3\n'
    assert solve('6 5 2 12\n2 8 9 6 6 1\n') == '1017\n'
    assert solve('6 5 9 11\n8 1 2 1 8 2\n') == '640\n'
    assert solve('6 5 7 10\n9 6 9 8 8 8\n') == '0\n'
    assert solve('6 5 12 23\n5 8 2 6 5 5\n') == '294\n'
    assert solve('6 5 6 22\n6 1 6 1 4 1\n') == '680\n'
    assert solve('100 1000000000 42 97\n2 5 1 8 8 1 5 2 1 2 5 1 8 8 1 5 2 1 2 5 1 8 8 1 5 2 1 2 5 1 8 8 1 5 2 1 2 5 1 8 8 1 5 2 1 2 5 1 8 8 1 5 2 1 2 5 1 8 8 1 5 2 1 2 5 1 8 8 1 5 2 1 2 5 1 8 8 1 5 2 1 2 5 1 8 8 1 5 2 1 2 5 1 8 8 1 5 2 1 2\n') == '590949100\n'
    print('OK')

if __name__ == '__main__':
    main()
