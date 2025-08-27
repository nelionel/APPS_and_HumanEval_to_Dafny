import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n4 100\n0 0 0 0\n1 2\n1\n3 4\n1 4 1\n3 2\n0 1 3\n3 9\n0 59049 810\n') == 'YES\nYES\nNO\nNO\nYES\n'
    assert solve('3\n5 2\n1 2 4 8 17\n2 3\n1 2\n4 3\n10 4 13 12\n') == 'NO\nNO\nNO\n'
    assert solve('1\n1 10\n10000000000000000\n') == 'YES\n'
    assert solve('1\n1 100\n10000000000000000\n') == 'YES\n'
    assert solve('1\n2 2\n2251799813685248 2251799813685248\n') == 'NO\n'
    assert solve('1\n2 2\n9007199254740992 9007199254740992\n') == 'NO\n'
    assert solve('1\n2 2\n1099511627776 1099511627776\n') == 'NO\n'
    assert solve('1\n2 2\n1125899906842624 1125899906842624\n') == 'NO\n'
    assert solve('1\n2 2\n1024 3072\n') == 'NO\n'
    assert solve('1\n23 100\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23\n') == 'NO\n'
    assert solve('1\n2 10\n5 20\n') == 'NO\n'
    assert solve('1\n1 3\n2\n') == 'NO\n'
    assert solve('2\n1 16\n100\n1 16\n1000\n') == 'NO\nNO\n'
    assert solve('1\n1 9\n18\n') == 'NO\n'
    assert solve('1\n1 16\n255\n') == 'NO\n'
    assert solve('1\n1 16\n1000\n') == 'NO\n'
    assert solve('1\n1 4\n3\n') == 'NO\n'
    assert solve('1\n1 63\n3735006104496620\n') == 'NO\n'
    assert solve('1\n1 9\n11\n') == 'NO\n'
    assert solve('1\n1 8\n12\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
