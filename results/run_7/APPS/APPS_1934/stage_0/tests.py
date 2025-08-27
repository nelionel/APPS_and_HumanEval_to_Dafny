import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n1 1 2 3 2\n1 5\n2 4\n3 5\n') == '1\n-1\n2\n'
    assert solve('6 5\n1 2 1 3 2 3\n4 6\n1 3\n2 5\n2 4\n1 6\n') == '2\n2\n3\n-1\n2\n'
    assert solve('10 6\n2 2 1 5 6 4 9 8 5 4\n1 2\n1 10\n2 10\n2 9\n5 5\n2 8\n') == '1\n1\n4\n5\n-1\n-1\n'
    assert solve('1 1\n1\n1 1\n') == '-1\n'
    assert solve('1 3\n1\n1 1\n1 1\n1 1\n') == '-1\n-1\n-1\n'
    assert solve('2 1\n1 1\n1 2\n') == '1\n'
    assert solve('2 1\n1 1\n1 1\n') == '-1\n'
    assert solve('2 5\n1 1\n1 1\n1 2\n2 2\n1 2\n1 1\n') == '-1\n1\n-1\n1\n-1\n'
    assert solve('2 4\n1 2\n1 1\n1 2\n2 2\n1 2\n') == '-1\n-1\n-1\n-1\n'
    print('OK')

if __name__ == '__main__':
    main()
