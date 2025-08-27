import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 10\n5 5\n10 1\n') == '75 110 60 '
    assert solve('3\n2 1\n1 2\n2 1\n') == '6 4 6 '
    assert solve('2\n1 5\n2 3\n') == '6 5 '
    assert solve('2\n2 3\n1 1\n') == '1 6 '
    assert solve('3\n1 10\n2 10\n3 10\n') == '50 40 30 '
    assert solve('3\n2 10\n1 9\n3 7\n') == '36 50 30 '
    assert solve('3\n1 1\n3 2\n2 3\n') == '15 9 8 '
    assert solve('3\n3 123\n1 456\n2 789\n') == '2367 3945 1824 '
    assert solve('3\n2 987\n3 654\n1 321\n') == '2616 2961 4935 '
    assert solve('3\n3 143\n2 543\n1 893\n') == '2679 3572 2715 '
    assert solve('2\n1 1\n1 2\n') == '2 1 '
    assert solve('3\n2 22\n1 11\n2 22\n') == '66 88 66 '
    assert solve('3\n1 11\n1 12\n1 13\n') == '26 26 24 '
    assert solve('3\n1 11\n1 12\n2 10\n') == '36 33 24 '
    assert solve('10\n6 20\n1 175\n1 758\n1 169\n2 490\n2 600\n4 463\n7 377\n9 40\n4 961\n') == '29791 34596 34596 34596 33635 33635 31713 28830 26908 25014 '
    assert solve('10\n8 158\n1 709\n6 766\n4 335\n5 356\n2 972\n1 108\n4 235\n3 631\n1 414\n') == '26244 33048 28188 30132 29160 25278 33048 30132 31104 33048 '
    assert solve('10\n7 549\n9 115\n8 141\n3 650\n5 730\n3 841\n7 18\n9 170\n2 217\n1 155\n') == '39527 37845 38686 42891 41209 37230 39527 37845 43732 44573 '
    assert solve('10\n6 386\n9 816\n9 268\n9 481\n8 284\n10 715\n9 351\n7 580\n4 327\n7 392\n') == '58752 49335 56304 56304 57120 55488 56304 57936 60384 57936 '
    assert solve('10\n9 292\n4 6\n6 638\n8 461\n10 970\n10 488\n9 769\n10 644\n8 280\n5 334\n') == '67900 72750 70810 68870 53061 66930 67900 66930 68870 71780 '
    assert solve('10\n10 1000\n10 1000\n10 1000\n10 1000\n10 1000\n10 1000\n10 1000\n10 1000\n10 1000\n10 1000\n') == '90000 90000 90000 90000 90000 90000 90000 90000 90000 90000 '
    print('OK')

if __name__ == '__main__':
    main()
