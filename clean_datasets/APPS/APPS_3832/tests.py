import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 1 1 1 1\n') == '1 2 2 \n'
    assert solve('3\n1 2 3\n') == '0 2 \n'
    assert solve('5\n1 2 3 2 2\n') == '0 1 3 \n'
    assert solve('1\n10\n') == '0 \n'
    assert solve('2\n1 100\n') == '0 \n'
    assert solve('2\n2 2\n') == '1 \n'
    assert solve('10\n2 2 4 4 3 1 1 2 3 2\n') == '0 1 2 3 5 \n'
    assert solve('10\n32 48 20 20 15 2 11 5 10 34\n') == '0 0 0 1 31 \n'
    assert solve('10\n99 62 10 47 53 9 83 33 15 24\n') == '0 0 0 0 91 \n'
    assert solve('10\n1 2 3 4 5 6 7 8 9 10\n') == '0 2 4 6 8 \n'
    assert solve('10\n5 1 6 2 8 3 4 10 9 7\n') == '0 0 0 0 3 \n'
    assert solve('9\n1 100 1 100 1 100 1 100 1\n') == '0 0 0 0 400 \n'
    assert solve('10\n8 9 7 6 3 2 3 2 2 1\n') == '0 0 1 3 8 \n'
    assert solve('10\n1 1 1 3 1 2 4 5 6 10\n') == '0 0 1 3 6 \n'
    assert solve('10\n2 1 3 4 5 6 7 8 9 10\n') == '0 0 2 4 6 \n'
    assert solve('10\n1 2 3 4 9 8 6 7 5 10\n') == '0 0 0 2 4 \n'
    assert solve('10\n6 7 3 9 1 10 5 2 8 4\n') == '0 0 0 0 11 \n'
    assert solve('10\n1 1 1 1 1 1 1 1 1 1\n') == '1 2 3 4 5 \n'
    assert solve('50\n61 58 44 42 53 21 48 34 18 60 51 66 56 50 46 9 5 13 40 40 34 21 32 6 58 67 58 48 41 19 65 31 37 51 21 66 5 41 68 42 22 59 7 67 13 50 30 38 27 25\n') == '0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 4 9 15 23 33 47 62 90 166 \n'
    assert solve('100\n27 69 16 53 7 18 40 24 39 16 31 55 65 20 16 22 61 68 62 31 25 7 40 12 69 15 54 30 69 46 44 2 52 69 19 25 3 53 12 24 47 53 66 9 30 57 9 59 68 8 11 31 43 57 7 62 9 12 26 33 5 33 33 28 36 28 39 49 33 24 11 45 26 35 68 41 63 26 28 40 20 58 39 46 61 14 26 45 33 21 61 67 68 27 22 64 49 45 51 35\n') == '0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1 4 11 18 25 33 43 55 68 83 103 125 150 176 241 309 406 519 656 \n'
    print('OK')

if __name__ == '__main__':
    main()
