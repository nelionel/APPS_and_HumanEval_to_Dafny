import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2 2 4\n') == '1\n'
    assert solve('3\n2 3 3\n') == '2\n'
    assert solve('3\n2 3 1\n') == '3\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('16\n1 4 13 9 11 16 14 6 5 12 7 8 15 2 3 10\n') == '105\n'
    assert solve('20\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20\n') == '1\n'
    assert solve('20\n11 14 2 10 17 5 9 6 18 3 17 7 4 15 17 1 4 14 10 11\n') == '7\n'
    assert solve('100\n46 7 63 48 75 82 85 90 65 23 36 96 96 29 76 67 26 2 72 76 18 30 48 98 100 61 55 74 18 28 36 89 4 65 94 48 53 19 66 77 91 35 94 97 19 45 82 56 11 23 24 51 62 85 25 11 68 19 57 92 53 31 36 28 70 36 62 78 19 10 12 35 46 74 31 79 15 98 15 80 24 59 98 96 92 1 92 16 13 73 99 100 76 52 52 40 85 54 49 89\n') == '24\n'
    assert solve('100\n61 41 85 52 22 82 98 25 60 35 67 78 65 69 55 86 34 91 92 36 24 2 26 15 76 99 4 95 79 31 13 16 100 83 21 90 73 32 19 33 77 40 72 62 88 43 84 14 10 9 46 70 23 45 42 96 94 38 97 58 47 93 59 51 57 7 27 74 1 30 64 3 63 49 50 54 5 37 48 11 81 44 12 17 75 71 89 39 56 20 6 8 53 28 80 66 29 87 18 68\n') == '14549535\n'
    assert solve('2\n1 2\n') == '1\n'
    assert solve('2\n1 1\n') == '1\n'
    assert solve('2\n2 2\n') == '1\n'
    assert solve('2\n2 1\n') == '2\n'
    assert solve('5\n2 1 2 3 4\n') == '4\n'
    assert solve('3\n2 1 2\n') == '2\n'
    assert solve('4\n2 1 2 3\n') == '2\n'
    assert solve('6\n2 1 2 3 4 5\n') == '4\n'
    assert solve('4\n2 3 1 1\n') == '3\n'
    assert solve('5\n2 3 1 1 4\n') == '3\n'
    assert solve('6\n2 3 1 1 4 5\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
