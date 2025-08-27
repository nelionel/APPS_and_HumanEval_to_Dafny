import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 2 1\n') == 'yes\n1 3\n'
    assert solve('4\n2 1 3 4\n') == 'yes\n1 2\n'
    assert solve('4\n3 1 2 4\n') == 'no\n'
    assert solve('2\n1 2\n') == 'yes\n1 1\n'
    assert solve('2\n58 4\n') == 'yes\n1 2\n'
    assert solve('5\n69 37 27 4 2\n') == 'yes\n1 5\n'
    assert solve('9\n6 78 63 59 28 24 8 96 99\n') == 'yes\n2 7\n'
    assert solve('6\n19517752 43452931 112792556 68417469 779722934 921694415\n') == 'yes\n3 4\n'
    assert solve('6\n169793171 335736854 449917902 513287332 811627074 938727967\n') == 'yes\n1 1\n'
    assert solve('6\n509329 173849943 297546987 591032670 796346199 914588283\n') == 'yes\n1 1\n'
    assert solve('25\n46 45 37 35 26 25 21 19 11 3 1 51 54 55 57 58 59 62 66 67 76 85 88 96 100\n') == 'yes\n1 11\n'
    assert solve('46\n10 12 17 19 20 21 22 24 25 26 27 28 29 30 32 37 42 43 47 48 50 51 52 56 87 86 81 79 74 71 69 67 66 65 60 59 57 89 91 92 94 96 97 98 99 100\n') == 'yes\n25 37\n'
    assert solve('96\n1 2 22 21 20 19 18 17 16 15 14 13 12 11 10 9 8 7 6 5 4 3 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 68 69 70 71 72 73 74 75 76 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100\n') == 'yes\n3 22\n'
    assert solve('2\n404928771 698395106\n') == 'yes\n1 1\n'
    assert solve('2\n699573624 308238132\n') == 'yes\n1 2\n'
    assert solve('5\n75531609 242194958 437796493 433259361 942142185\n') == 'yes\n3 4\n'
    assert solve('5\n226959376 840957605 833410429 273566427 872976052\n') == 'yes\n2 4\n'
    assert solve('5\n373362086 994096202 767275079 734424844 515504383\n') == 'yes\n2 5\n'
    assert solve('5\n866379155 593548704 259097686 216134784 879911740\n') == 'yes\n1 4\n'
    assert solve('5\n738083041 719956102 420866851 307749161 257917459\n') == 'yes\n1 5\n'
    print('OK')

if __name__ == '__main__':
    main()
