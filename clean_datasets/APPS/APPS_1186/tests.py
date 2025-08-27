import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == 'NO\nNO\n'
    assert solve('6\n') == 'YES\n6 5 4 3 2 1 \nYES\n3 6 2 5 1 4\n'
    assert solve('15\n') == 'NO\nYES\n7 3 6 5 1 2 4 9 10 11 12 13 14 15 8\n'
    assert solve('16\n') == 'YES\n14 13 12 11 10 9 8 7 6 5 4 3 2 1 16 15 \nNO\n'
    assert solve('17\n') == 'NO\nYES\n7 3 6 5 1 2 4 9 10 11 12 13 14 15 8 17 16\n'
    assert solve('1\n') == 'NO\nNO\n'
    assert solve('2\n') == 'YES\n2 1 \nNO\n'
    assert solve('4\n') == 'YES\n2 1 4 3 \nNO\n'
    assert solve('5\n') == 'NO\nNO\n'
    assert solve('7\n') == 'NO\nYES\n7 3 6 5 1 2 4\n'
    assert solve('8\n') == 'YES\n6 5 4 3 2 1 8 7 \nNO\n'
    assert solve('9\n') == 'NO\nYES\n7 3 6 5 1 2 4 9 8\n'
    assert solve('10\n') == 'YES\n2 1 4 3 10 9 8 7 6 5 \nYES\n7 3 6 5 1 2 4 9 10 8\n'
    assert solve('31\n') == 'NO\nYES\n7 3 6 5 1 2 4 9 10 11 12 13 14 15 8 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 16\n'
    assert solve('32\n') == 'YES\n30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 32 31 \nNO\n'
    assert solve('33\n') == 'NO\nYES\n7 3 6 5 1 2 4 9 10 11 12 13 14 15 8 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 16 33 32\n'
    assert solve('63\n') == 'NO\nYES\n7 3 6 5 1 2 4 9 10 11 12 13 14 15 8 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 16 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 32\n'
    assert solve('64\n') == 'YES\n62 61 60 59 58 57 56 55 54 53 52 51 50 49 48 47 46 45 44 43 42 41 40 39 38 37 36 35 34 33 32 31 30 29 28 27 26 25 24 23 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 2 1 64 63 \nNO\n'
    assert solve('65\n') == 'NO\nYES\n7 3 6 5 1 2 4 9 10 11 12 13 14 15 8 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 16 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 32 65 64\n'
    assert solve('127\n') == 'NO\nYES\n7 3 6 5 1 2 4 9 10 11 12 13 14 15 8 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 16 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 32 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119 120 121 122 123 124 125 126 127 64\n'
    print('OK')

if __name__ == '__main__':
    main()
