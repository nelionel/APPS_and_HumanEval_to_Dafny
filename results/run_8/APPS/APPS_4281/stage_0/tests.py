import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2 4 4\n') == '2 4\n'
    assert solve('9\n1 1 8 8 8 4 4 4 4\n') == '3 8\n'
    assert solve('7\n4 3 7 1 4 3 3\n') == '3 6\n'
    assert solve('1\n1\n') == '1 1\n'
    assert solve('2\n1 1\n') == '1 2\n'
    assert solve('2\n1 2\n') == '1 2\n'
    assert solve('9\n9 5 7 9 6 4 6 4 8\n') == '2 8\n'
    assert solve('10\n1 2 3 4 5 6 7 8 9 10\n') == '4 10\n'
    assert solve('10\n6 6 6 6 6 6 6 6 6 6\n') == '1 3\n'
    assert solve('10\n10 7 10 10 7 10 7 7 10 10\n') == '2 6\n'
    assert solve('10\n6 8 9 6 5 9 4 8 8 6\n') == '2 8\n'
    assert solve('10\n8 8 1 1 1 2 7 7 8 4\n') == '3 9\n'
    print('OK')

if __name__ == '__main__':
    main()
