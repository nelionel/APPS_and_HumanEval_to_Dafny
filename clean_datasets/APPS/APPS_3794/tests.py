import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 3 6 7\n') == 'YES\n2 2 1 1 \n'
    assert solve('5\n6 15 35 77 22\n') == 'YES\n2 1 2 1 1 \n'
    assert solve('5\n6 10 15 1000 75\n') == 'NO\n'
    assert solve('3\n8 1 6\n') == 'NO\n'
    assert solve('4\n84 33 80 6\n') == 'NO\n'
    assert solve('5\n1116 1968 609 9549 7067\n') == 'NO\n'
    assert solve('3\n130070951 898378379 47324156\n') == 'NO\n'
    assert solve('6\n10 7 9 8 3 3\n') == 'YES\n2 2 1 1 1 1 \n'
    assert solve('5\n89 20 86 81 62\n') == 'YES\n2 2 1 1 1 \n'
    assert solve('9\n3310 970 6688 5121 1365 3683 2311 198 5135\n') == 'YES\n2 1 1 2 1 1 1 1 1 \n'
    assert solve('5\n45465196 705431157 322218351 266523213 868150890\n') == 'NO\n'
    assert solve('14\n3 9 1 1 8 4 1 1 2 7 7 6 1 4\n') == 'YES\n2 1 2 1 1 1 1 1 1 1 1 1 1 1 \n'
    assert solve('7\n73 100 46 81 2 8 91\n') == 'YES\n2 2 1 1 1 1 1 \n'
    assert solve('14\n1194 534 1885 1957 254 4594 5725 9316 6803 9967 7307 2555 7575 6790\n') == 'YES\n2 1 2 1 1 1 1 1 1 1 1 1 1 1 \n'
    assert solve('15\n375441617 906537258 612927966 229815572 356633329 58381514 267823308 780622924 21963354 760557919 412922300 142594759 151583393 554959028 819248602\n') == 'YES\n2 2 1 1 1 1 1 1 1 1 1 1 1 1 1 \n'
    assert solve('3\n10 10 1\n') == 'NO\n'
    assert solve('6\n53 9 79 47 2 64\n') == 'YES\n2 2 1 1 1 1 \n'
    assert solve('16\n4407 4963 2651 856 7102 4289 1826 3162 1642 2694 8005 7283 4719 5358 7779 7017\n') == 'YES\n2 2 1 1 1 1 1 1 1 1 1 1 1 1 1 1 \n'
    assert solve('2\n683616480 781141120\n') == 'NO\n'
    assert solve('29\n1 8 8 5 3 8 5 6 8 4 2 7 1 6 8 1 4 7 2 6 5 3 9 4 8 2 7 9 6\n') == 'YES\n2 1 2 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 \n'
    print('OK')

if __name__ == '__main__':
    main()
