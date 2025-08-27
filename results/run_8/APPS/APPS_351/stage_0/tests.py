import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n2 1 9\n') == '1\n'
    assert solve('4 20\n10 3 6 3\n') == '0\n'
    assert solve('1 1000000000\n1\n') == '0\n'
    assert solve('1 1\n3\n') == '1\n'
    assert solve('50 100\n74 55 33 5 83 24 75 59 30 36 13 4 62 28 96 17 6 35 45 53 33 11 37 93 34 79 61 72 13 31 44 75 7 3 63 46 18 16 44 89 62 25 32 12 38 55 75 56 61 82\n') == '0\n'
    assert solve('100 10\n246 286 693 607 87 612 909 312 621 37 801 558 504 914 416 762 187 974 976 123 635 488 416 659 988 998 93 662 92 749 889 78 214 786 735 625 921 372 713 617 975 119 402 411 878 138 548 905 802 762 940 336 529 373 745 835 805 880 816 94 166 114 475 699 974 462 61 337 555 805 968 815 392 746 591 558 740 380 668 29 881 151 387 986 174 923 541 520 998 947 535 651 103 584 664 854 180 852 726 93\n') == '1\n'
    assert solve('2 1\n1 1000000000\n') == '29\n'
    assert solve('29 2\n1 3 7 15 31 63 127 255 511 1023 2047 4095 8191 16383 32767 65535 131071 262143 524287 1048575 2097151 4194303 8388607 16777215 33554431 67108863 134217727 268435455 536870911\n') == '27\n'
    assert solve('1 1\n1000000000\n') == '29\n'
    assert solve('7 6\n4 20 16 14 3 17 4\n') == '1\n'
    assert solve('2 1\n3 6\n') == '1\n'
    assert solve('1 1\n20\n') == '4\n'
    assert solve('5 2\n86 81 53 25 18\n') == '4\n'
    assert solve('4 1\n88 55 14 39\n') == '4\n'
    assert solve('3 1\n2 3 6\n') == '0\n'
    assert solve('3 2\n4 9 18\n') == '1\n'
    assert solve('5 3\n6 6 6 13 27\n') == '2\n'
    assert solve('5 1\n23 8 83 26 18\n') == '4\n'
    assert solve('3 1\n4 5 6\n') == '1\n'
    assert solve('3 1\n1 3 6\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
