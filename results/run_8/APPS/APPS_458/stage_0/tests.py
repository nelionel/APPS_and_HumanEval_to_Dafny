import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2 8\n') == '3\n10 2008 13726 '
    assert solve('1 2 -18\n') == '0\n'
    assert solve('2 2 -1\n') == '4\n1 31 337 967 '
    assert solve('1 1 0\n') == '9\n1 2 3 4 5 6 7 8 9 '
    assert solve('1 37 963\n') == '16\n1000 1111 1222 1333 1370 1407 1444 1481 1518 1555 1592 1629 1666 1777 1888 1999 '
    assert solve('1 298 -1665\n') == '17\n123 421 1017 1315 1613 1911 2209 2507 2805 4295 4593 4891 5189 5487 5785 6679 6977 '
    assert solve('1 3034 -9234\n') == '23\n12004 21106 24140 30208 33242 39310 42344 48412 51446 54480 57514 60548 63582 66616 69650 72684 75718 78752 81786 87854 90888 96956 99990 '
    assert solve('5 9998 9998\n') == '0\n'
    assert solve('5 10000 10000\n') == '0\n'
    assert solve('5 65 352\n') == '1\n208000352 '
    assert solve('5 9999 9999\n') == '0\n'
    assert solve('4 2099 -38\n') == '0\n'
    assert solve('1 1 -6708\n') == '0\n'
    assert solve('5 36 -46\n') == '0\n'
    assert solve('5 8975 -4\n') == '0\n'
    assert solve('3 2794 -3354\n') == '5\n165733932 308990694 392855398 415958984 999999980 '
    assert solve('5 1 4473\n') == '11\n1424330 14353380 17214841 52526348 60470649 69348430 164920697 184532598 205967449 418199966 459169497 '
    assert solve('5 1 -9999\n') == '6\n90001 2466100 17200369 52511876 60456177 205952977 '
    assert solve('4 4 6\n') == '13\n10 1030 40006 114250 202506 262150 521290 937030 1562506 2458630 3694090 4743690 7496650 '
    assert solve('5 19 -666\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
