import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\nUUD\n') == '5 6 3 '
    assert solve('10\nUUDUDUUDDU\n') == '5 12 23 34 36 27 18 11 6 1 '
    assert solve('10\nDUDDUUDUDD\n') == '1 4 7 14 23 32 30 19 12 5 '
    assert solve('1\nD\n') == '1 '
    assert solve('2\nDU\n') == '1 1 '
    assert solve('3\nDUU\n') == '1 2 1 '
    assert solve('4\nDDDU\n') == '1 2 3 1 '
    assert solve('5\nDDDUD\n') == '1 2 3 6 3 '
    assert solve('50\nDDDDDDDDDDDDDDDDDDDDDDDDDUUUUUUUUUUUUUUUUUUUUUUUUU\n') == '1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 '
    assert solve('50\nUUUUUUUUUUUUUUUUUUUUUUUUUDDDDDDDDDDDDDDDDDDDDDDDDD\n') == '51 102 153 204 255 306 357 408 459 510 561 612 663 714 765 816 867 918 969 1020 1071 1122 1173 1224 1275 1275 1224 1173 1122 1071 1020 969 918 867 816 765 714 663 612 561 510 459 408 357 306 255 204 153 102 51 '
    assert solve('1\nD\n') == '1 '
    assert solve('1\nU\n') == '1 '
    print('OK')

if __name__ == '__main__':
    main()
