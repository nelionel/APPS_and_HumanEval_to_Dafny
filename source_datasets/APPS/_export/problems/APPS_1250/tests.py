import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '-1\n'
    assert solve('2\n') == '-1\n'
    assert solve('3\n') == '3 2 1 '
    assert solve('4\n') == '4 3 2 1 '
    assert solve('5\n') == '5 4 3 2 1 '
    assert solve('6\n') == '6 5 4 3 2 1 '
    assert solve('7\n') == '7 6 5 4 3 2 1 '
    assert solve('8\n') == '8 7 6 5 4 3 2 1 '
    assert solve('9\n') == '9 8 7 6 5 4 3 2 1 '
    assert solve('50\n') == '50 49 48 47 46 45 44 43 42 41 40 39 38 37 36 35 34 33 32 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 '
    assert solve('22\n') == '22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 '
    assert solve('34\n') == '34 33 32 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 '
    assert solve('50\n') == '50 49 48 47 46 45 44 43 42 41 40 39 38 37 36 35 34 33 32 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 '
    assert solve('12\n') == '12 11 10 9 8 7 6 5 4 3 2 1 '
    assert solve('26\n') == '26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 '
    assert solve('38\n') == '38 37 36 35 34 33 32 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 '
    assert solve('4\n') == '4 3 2 1 '
    assert solve('18\n') == '18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 '
    assert solve('30\n') == '30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 '
    assert solve('46\n') == '46 45 44 43 42 41 40 39 38 37 36 35 34 33 32 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 '
    print('OK')

if __name__ == '__main__':
    main()
