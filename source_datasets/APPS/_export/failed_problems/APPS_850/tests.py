import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n100 10 1 0\n') == '4\n0 1 10 100 '
    assert solve('3\n2 70 3\n') == '2\n2 70 '
    assert solve('39\n16 72 42 70 17 36 32 40 47 94 27 30 100 55 23 77 67 28 49 50 53 83 38 33 60 65 62 64 6 66 69 86 96 75 85 0 89 73 29\n') == '4\n0 6 30 100 '
    assert solve('50\n20 67 96 6 75 12 37 46 38 86 83 22 10 8 21 2 93 9 81 49 69 52 63 62 70 92 97 40 47 99 16 85 48 77 39 100 28 5 11 44 89 1 19 42 35 27 7 14 88 33\n') == '3\n1 10 100 '
    assert solve('2\n1 2\n') == '1\n1 '
    assert solve('73\n39 66 3 59 40 93 72 34 95 79 83 65 99 57 48 44 82 76 31 21 64 19 53 75 37 16 43 5 47 24 15 22 20 55 45 74 42 10 61 49 23 80 35 62 2 9 67 97 51 81 1 70 88 63 33 25 68 13 69 71 73 6 18 52 41 38 96 46 92 85 14 36 100\n') == '3\n1 10 100 '
    assert solve('15\n74 90 73 47 36 44 81 21 66 92 2 38 62 72 49\n') == '2\n2 90 '
    assert solve('5\n23 75 38 47 70\n') == '1\n23 '
    assert solve('12\n89 61 45 92 22 3 94 66 48 21 54 14\n') == '1\n3 '
    assert solve('1\n99\n') == '1\n99 '
    assert solve('1\n0\n') == '1\n0 '
    assert solve('2\n100 1\n') == '2\n1 100 '
    assert solve('3\n1 100 99\n') == '2\n1 100 '
    assert solve('2\n5 6\n') == '1\n5 '
    assert solve('81\n11 12 13 14 15 16 17 18 19 21 22 23 24 25 26 27 28 29 31 32 33 34 35 36 37 38 39 41 42 43 44 45 46 47 48 49 51 52 53 54 55 56 57 58 59 61 62 63 64 65 66 67 68 69 71 72 73 74 75 76 77 78 79 81 82 83 84 85 86 87 88 89 91 92 93 94 95 96 97 98 99\n') == '1\n11 '
    assert solve('3\n99 10 6\n') == '2\n6 10 '
    assert solve('4\n11 10 100 3\n') == '3\n3 10 100 '
    assert solve('2\n99 6\n') == '1\n6 '
    assert solve('3\n23 0 100\n') == '3\n0 23 100 '
    assert solve('2\n43 0\n') == '2\n0 43 '
    print('OK')

if __name__ == '__main__':
    main()
