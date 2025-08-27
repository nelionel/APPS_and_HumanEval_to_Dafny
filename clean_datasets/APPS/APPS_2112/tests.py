import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n5 2 3\n3 1 4 5 2\n3 5\n') == '8\n'
    assert solve('4 4\n5 1 4\n4 3 1 2\n2 4 3 1\n') == '-1\n'
    assert solve('4 4\n2 1 11\n1 3 2 4\n1 3 2 4\n') == '0\n'
    assert solve('23 5\n10 3 3\n2 1 4 11 8 10 5 6 7 9 12 3 14 13 16 18 21 15 17 19 20 23 22\n4 6 3 18 23\n') == '56\n'
    assert solve('23 5\n10 3 4\n2 1 4 11 8 10 5 6 7 9 12 3 14 13 16 18 21 15 17 19 20 23 22\n4 6 3 18 23\n') == '64\n'
    assert solve('1 1\n2 1 2\n1\n1\n') == '0\n'
    assert solve('4 4\n10 1 5\n1 2 3 4\n1 3 2 4\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
