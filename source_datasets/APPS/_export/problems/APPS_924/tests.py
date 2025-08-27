import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 2 5\n1 3 5\n') == '2\n'
    assert solve('0 1 3\n2 3 6\n') == '1\n'
    assert solve('0 1 5\n2 4 5\n') == '0\n'
    assert solve('1 8 10\n0 7 9\n') == '8\n'
    assert solve('11 13 18\n4 6 12\n') == '2\n'
    assert solve('7 13 18\n2 6 12\n') == '5\n'
    assert solve('372839920 992839201 1000000000\n100293021 773829394 999999993\n') == '619999282\n'
    assert solve('100293023 882738299 1000000000\n0 445483940 500000000\n') == '382738300\n'
    assert solve('339403920 743344311 1000000000\n1 403940389 403940390\n') == '403940389\n'
    assert solve('999999999 999999999 1000000000\n0 0 999999998\n') == '0\n'
    assert solve('0 3 6\n1 1 2\n') == '1\n'
    assert solve('0 0 3\n1 7 8\n') == '1\n'
    assert solve('0 3 20\n6 8 10\n') == '0\n'
    assert solve('1 199999999 200000000\n57 777777777 1000000000\n') == '199999999\n'
    assert solve('199288399 887887887 900000000\n0 299999889 299999900\n') == '299999890\n'
    assert solve('0 445444445 999999998\n53 445444497 999999992\n') == '445444445\n'
    assert solve('1 666666661 998776554\n5 666666666 999999999\n') == '666666660\n'
    assert solve('14 882991007 999999990\n24 882991017 999999230\n') == '882990994\n'
    assert solve('111000111 111000119 999999994\n111000103 111000110 999999973\n') == '7\n'
    assert solve('45 57 500000000\n10203 39920 700000000\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
