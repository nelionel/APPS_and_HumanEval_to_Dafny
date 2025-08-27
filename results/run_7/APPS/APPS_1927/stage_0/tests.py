import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4\n3 5 1 4\n') == '1 3\n2 5\n1 4\n1 5\n1 5\n'
    assert solve('4 3\n1 2 4\n') == '1 3\n1 2\n3 4\n1 4\n'
    assert solve('5 1\n1\n') == '1 1\n2 2\n3 3\n4 4\n5 5\n'
    assert solve('5 5\n1 1 4 2 2\n') == '1 3\n1 3\n3 4\n1 4\n5 5\n'
    assert solve('10 20\n10 1 5 7 1 2 5 3 6 3 9 4 3 4 9 6 8 4 9 6\n') == '1 8\n1 7\n1 6\n1 9\n1 6\n1 8\n1 9\n1 10\n1 10\n1 10\n'
    assert solve('1 1\n1\n') == '1 1\n'
    assert solve('1 2\n1 1\n') == '1 1\n'
    assert solve('2 1\n2\n') == '1 2\n1 2\n'
    assert solve('2 1\n1\n') == '1 1\n2 2\n'
    print('OK')

if __name__ == '__main__':
    main()
