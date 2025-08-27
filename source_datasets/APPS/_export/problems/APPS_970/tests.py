import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n1 2 6\n') == '2\n'
    assert solve('10\n1 2 3 4 5\n') == '10\n'
    assert solve('2\n2\n') == '0\n'
    assert solve('100\n2 4 6 8 10 12 14 16 18 20 22 24 26 28 30 32 34 36 38 40 42 44 46 48 50 52 54 56 58 60 62 64 66 68 70 72 74 76 78 80 82 84 86 88 90 92 94 96 98 100\n') == '0\n'
    assert solve('100\n93 54 57 61 68 66 70 96 64 82 80 75 69 77 76 94 67 86 90 73 74 58 100 83 92 89 56 99 88 59 95 72 81 51 85 71 97 60 91 63 65 98 79 84 53 62 87 55 52 78\n') == '1225\n'
    assert solve('100\n41 13 29 11 25 15 6 23 28 50 48 17 3 9 44 24 5 19 34 22 33 32 20 16 35 37 4 10 46 2 39 40 47 49 36 42 1 30 43 21 14 7 18 45 31 8 12 26 27 38\n') == '1225\n'
    assert solve('96\n12 58 70 19 65 61 41 46 15 92 64 72 9 26 53 37 2 3 1 40 10 8 94 66 50 34 36 96 47 78 7 57 5 6 17 69 28 88 89 49 55 81 35 22 25 79 86 59\n') == '152\n'
    assert solve('10\n5 6 7 8 9\n') == '7\n'
    assert solve('20\n1 2 3 4 5 6 7 8 9 10\n') == '45\n'
    assert solve('10\n6 7 8 9 10\n') == '10\n'
    assert solve('10\n9 8 7 6 5\n') == '7\n'
    assert solve('6\n1 5 6\n') == '2\n'
    assert solve('12\n1 7 8 9 10 12\n') == '7\n'
    assert solve('6\n1 4 5\n') == '1\n'
    assert solve('24\n10 21 15 3 11 4 18 24 16 22 14 9\n') == '11\n'
    assert solve('20\n3 4 6 7 8 10 11 13 14 17\n') == '15\n'
    assert solve('10\n10 9 8 1 5\n') == '5\n'
    assert solve('100\n84 10 26 79 58 93 67 85 7 2 99 4 47 45 75 22 32 82 65 53 63 49 42 52 12 69 86 46 25 76 40 15 13 78 8 81 62 28 60 21 27 80 98 56 3 36 54 16 50 43\n') == '104\n'
    assert solve('10\n1 7 8 9 10\n') == '7\n'
    assert solve('10\n1 4 6 8 10\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
