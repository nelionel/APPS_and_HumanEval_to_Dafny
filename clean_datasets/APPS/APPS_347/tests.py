import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('20 40 60 80 100\n0 1 2 3 4\n1 0\n') == '4900\n'
    assert solve('119 119 119 119 119\n0 0 0 0 0\n10 0\n') == '4930\n'
    assert solve('3 6 13 38 60\n6 10 10 3 8\n9 9\n') == '5088\n'
    assert solve('21 44 11 68 75\n6 2 4 8 4\n2 8\n') == '4522\n'
    assert solve('16 112 50 114 68\n1 4 8 4 9\n19 11\n') == '5178\n'
    assert solve('55 66 75 44 47\n6 0 6 6 10\n19 0\n') == '6414\n'
    assert solve('47 11 88 5 110\n6 10 4 2 3\n10 6\n') == '5188\n'
    assert solve('5 44 61 103 92\n9 0 10 4 8\n15 7\n') == '4914\n'
    assert solve('115 53 96 62 110\n7 8 1 7 9\n7 16\n') == '3416\n'
    assert solve('102 83 26 6 11\n3 4 1 8 3\n17 14\n') == '6704\n'
    assert solve('36 102 73 101 19\n5 9 2 2 6\n4 13\n') == '4292\n'
    assert solve('40 115 93 107 113\n5 7 2 6 8\n6 17\n') == '2876\n'
    assert solve('53 34 53 107 81\n4 3 1 10 8\n7 7\n') == '4324\n'
    assert solve('113 37 4 84 66\n2 0 10 3 0\n20 19\n') == '6070\n'
    assert solve('10 53 101 62 1\n8 0 9 7 9\n0 11\n') == '4032\n'
    assert solve('45 45 75 36 76\n6 2 2 0 0\n8 17\n') == '5222\n'
    assert solve('47 16 44 78 111\n7 9 8 0 2\n1 19\n') == '3288\n'
    assert solve('7 54 39 102 31\n6 0 2 10 1\n18 3\n') == '6610\n'
    assert solve('0 46 86 72 40\n1 5 5 5 9\n6 5\n') == '4924\n'
    assert solve('114 4 45 78 113\n0 4 8 10 2\n10 12\n') == '4432\n'
    print('OK')

if __name__ == '__main__':
    main()
