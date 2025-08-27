import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 3 3 7\n') == '2\n'
    assert solve('2\n1 100000\n') == '0\n'
    assert solve('5\n3 1 4 4 2\n') == '2\n'
    assert solve('3\n1 10 11\n') == '1\n'
    assert solve('60\n36 91 2 38 37 49 48 11 59 67 53 56 35 60 87 59 60 16 73 34 15 4 57 40 38 44 4 80 63 26 94 99 68 47 88 4 96 36 15 54 54 19 9 88 78 47 99 90 63 23 23 77 79 31 68 68 75 71 100 37\n') == '96\n'
    assert solve('3\n1 2 4\n') == '1\n'
    assert solve('4\n1 5 6 7\n') == '2\n'
    assert solve('4\n12 8 7 4\n') == '4\n'
    assert solve('23\n48 76 49 46 54 10 7 11 48 78 1 44 36 64 73 19 80 83 81 59 19 18 8\n') == '76\n'
    assert solve('5\n1 12 13 14 15\n') == '3\n'
    assert solve('3\n1 3 4\n') == '1\n'
    assert solve('6\n1 47 66 81 19 95\n') == '76\n'
    assert solve('12\n1 2 3 4 5 6 7 8 9 10 11 12\n') == '10\n'
    assert solve('4\n1 2 3 7\n') == '2\n'
    assert solve('3\n1 4 4\n') == '0\n'
    assert solve('23\n5 61 68 76 70 87 26 55 83 93 95 45 90 36 95 99 72 10 97 22 13 23 100\n') == '90\n'
    assert solve('4\n1 6 7 9\n') == '3\n'
    assert solve('24\n93 94 43 61 84 67 63 4 42 4 40 1 37 57 51 68 19 18 92 44 62 62 38 51\n') == '90\n'
    assert solve('3\n1 345 347\n') == '2\n'
    assert solve('3\n4 5 5\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
