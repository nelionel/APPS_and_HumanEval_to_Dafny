import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 2\n') == '2\n1 6 \n'
    assert solve('5 1\n') == '2\n1 4 \n'
    assert solve('10 0\n') == '10\n1 2 3 4 5 6 7 8 9 10 \n'
    assert solve('10 1\n') == '4\n1 4 7 10 \n'
    assert solve('10 10\n') == '1\n10\n'
    assert solve('11 10\n') == '1\n11\n'
    assert solve('100 2\n') == '20\n3 8 13 18 23 28 33 38 43 48 53 58 63 68 73 78 83 88 93 98 \n'
    assert solve('100 200\n') == '1\n100\n'
    assert solve('1000 1000\n') == '1\n1000\n'
    assert solve('1000 31\n') == '16\n28 91 154 217 280 343 406 469 532 595 658 721 784 847 910 973 \n'
    assert solve('1 0\n') == '1\n1\n'
    assert solve('2 0\n') == '2\n1 2 \n'
    assert solve('3 0\n') == '3\n1 2 3 \n'
    assert solve('4 0\n') == '4\n1 2 3 4 \n'
    assert solve('5 0\n') == '5\n1 2 3 4 5 \n'
    assert solve('15 0\n') == '15\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 \n'
    assert solve('153 0\n') == '153\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 101 102 103 104 105 106 107 108 109 110 111 112 113 114 115 116 117 118 119 120 121 122 123 124 125 126 127 128 129 130 131 132 133 134 135 136 137 138 139 140 141 142 143 144 145 146 147 148 149 150 151 152 153 \n'
    assert solve('1 1\n') == '1\n1\n'
    assert solve('2 1\n') == '1\n2\n'
    assert solve('3 1\n') == '1\n2\n'
    print('OK')

if __name__ == '__main__':
    main()
