import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 0 1 1 0 1\n1 2 2 2 2\n') == '1\n'
    assert solve('5\n1 0 1 0 1\n1 1 1 1\n') == '4\n'
    assert solve('8\n1 0 0 1 0 1 1 0\n1 1 2 2 3 3 3\n') == '4\n'
    assert solve('9\n1 1 0 0 1 0 1 0 1\n1 1 2 2 3 3 4 4\n') == '5\n'
    assert solve('100\n0 1 0 0 1 0 1 0 0 0 0 0 1 0 0 1 1 1 1 0 0 1 0 1 1 0 1 0 0 0 0 1 0 1 1 1 1 0 0 1 0 1 0 0 1 0 0 1 0 0 0 0 0 0 1 0 0 1 0 0 0 0 1 0 0 0 1 1 1 1 0 0 0 0 1 1 1 0 1 0 0 1 1 0 0 1 0 0 1 1 0 0 0 1 1 1 0 0 0 1\n1 2 3 4 2 6 5 5 4 8 10 8 1 14 5 16 3 11 13 11 12 8 11 22 8 17 19 5 15 27 14 13 12 4 6 2 10 25 36 14 16 14 19 15 37 12 45 39 34 48 18 3 4 23 1 14 39 26 22 43 17 17 16 27 24 53 57 25 21 55 12 63 12 34 4 2 54 34 5 61 72 10 83 5 28 77 61 40 18 87 21 43 3 9 15 81 70 56 65\n') == '42\n'
    assert solve('2\n1 0\n1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
