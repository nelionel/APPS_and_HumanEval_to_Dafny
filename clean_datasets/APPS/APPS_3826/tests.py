import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == '0\n'
    assert solve('4\n1 1 2 2\n') == '2\n'
    assert solve('5\n1 4 1 4 9\n') == '2\n'
    assert solve('10\n7 6 5 4 3 2 1 7 7 7\n') == '3\n'
    assert solve('1\n192901559\n') == '0\n'
    assert solve('2\n2 1\n') == '0\n'
    assert solve('8\n8 8 8 1 2 3 5 8\n') == '3\n'
    assert solve('12\n10 11 12 12 10 11 12 1 2 3 4 5\n') == '4\n'
    assert solve('10\n10 10 10 7 5 3 1 6 4 2\n') == '2\n'
    assert solve('15\n1 2 3 4 5 5 4 3 2 1 1 2 3 4 5\n') == '10\n'
    assert solve('23\n377591893 573551113 588143484 403344050 978839121 978839121 978839121 978839121 978839121 978839121 258460444 47026996 557747855 106846019 321206691 771678331 110479483 434020046 631317448 873248488 951781959 592552557 869237945\n') == '5\n'
    assert solve('10\n15 13 14 14 13 11 11 13 14 11\n') == '6\n'
    assert solve('10\n15 14 10 20 18 11 14 10 16 18\n') == '4\n'
    assert solve('87\n65 97 97 99 57 78 92 55 68 89 63 94 71 54 74 63 94 60 97 75 96 82 87 90 62 72 83 100 76 67 95 69 61 53 55 79 73 99 77 85 79 84 51 58 66 96 97 89 69 84 87 72 53 67 90 63 92 65 73 57 82 69 96 77 73 53 85 96 84 86 61 54 84 52 52 68 100 94 80 60 61 83 89 91 74 92 55\n') == '72\n'
    assert solve('9\n3 10 9 3 1 8 5 9 6\n') == '2\n'
    assert solve('9\n7 8 2 9 5 10 8 4 2\n') == '2\n'
    assert solve('12\n1 2 6 3 8 4 1 4 7 6 5 4\n') == '5\n'
    assert solve('8\n1 2 3 4 1 5 6 4\n') == '2\n'
    assert solve('12\n1 2 3 4 5 10 1 6 7 8 9 10\n') == '2\n'
    assert solve('8\n5 1 2 1 3 4 1 6\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
