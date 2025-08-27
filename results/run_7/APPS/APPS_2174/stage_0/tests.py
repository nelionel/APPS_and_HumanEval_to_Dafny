import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n3 0\n') == '2\n'
    assert solve('3\n-1 -1 2\n') == '6\n'
    assert solve('5\n-3 5 -3 3 3\n') == '10\n'
    assert solve('10\n9 6 -2 4 1 1 1 9 6 2\n') == '18\n'
    assert solve('9\n2 0 0 6 5 4 1 9 3\n') == '15\n'
    assert solve('100\n-77 57 -95 -23 53 -28 82 -83 38 -73 85 28 25 6 -43 4 -10 -30 -9 -92 14 34 -93 61 36 -100 90 -68 28 16 100 -3 97 30 36 -55 62 -62 53 74 -50 -23 67 11 22 -30 -19 83 7 84 43 90 -65 -75 -15 97 90 15 66 2 13 -91 91 -44 46 51 51 -58 95 77 20 30 76 79 91 60 76 2 82 42 -93 94 -57 88 65 -95 -66 100 -9 33 -67 54 -99 97 53 13 54 66 60 -48\n') == '3459\n'
    print('OK')

if __name__ == '__main__':
    main()
