import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 4 4\n1 1 3 5\n3 1 5 5\n') == 'NO\n'
    assert solve('3 3 7 5\n0 0 4 6\n0 0 7 4\n') == 'YES\n'
    assert solve('5 2 10 5\n3 1 7 6\n8 1 11 7\n') == 'YES\n'
    assert solve('0 0 1000000 1000000\n0 0 499999 1000000\n500000 0 1000000 1000000\n') == 'YES\n'
    assert solve('50 100 100000 99000\n13 4654 99999 1000000\n0 0 1000000 45653\n') == 'YES\n'
    assert solve('0 0 1000000 1000000\n0 0 1000000 999999\n0 0 999999 1000000\n') == 'YES\n'
    assert solve('0 0 1000000 1000000\n1 0 1000000 1000000\n0 0 1000000 999999\n') == 'YES\n'
    assert solve('128715 414887 594910 716176\n443190 112845 919607 589041\n76564 385268 123669 951664\n') == 'YES\n'
    assert solve('347722 718484 584813 736820\n280059 317406 997137 588815\n388486 281361 399827 854715\n') == 'YES\n'
    assert solve('0 0 1000000 1000000\n0 0 999999 1000000\n0 1 1000000 1000000\n') == 'YES\n'
    assert solve('50 100 100000 99000\n13 4654 999999 1000000\n0 0 1000000 45654\n') == 'NO\n'
    assert solve('50 100 100000 99000\n0 0 1 1\n999999 999999 1000000 1000000\n') == 'YES\n'
    assert solve('50 100 100000 99000\n0 0 100111 98999\n49 65999 100000 99431\n') == 'NO\n'
    assert solve('50 100 100000 99000\n0 0 99999 1000000\n51 0 100123 99321\n') == 'NO\n'
    assert solve('10 10 11 11\n10 10 11 11\n10 10 11 11\n') == 'NO\n'
    assert solve('50 100 100000 99000\n49 99 1000000 99000\n100 100 200 200\n') == 'NO\n'
    assert solve('50 100 100000 99000\n0 0 54443 1000000\n54443 3 1000000 99001\n') == 'NO\n'
    assert solve('50 100 100000 99000\n0 0 54443 1000000\n54444 3 1000000 99001\n') == 'YES\n'
    assert solve('0 0 1000000 1000000\n1 0 1000000 1000000\n0 1 1000000 1000000\n') == 'YES\n'
    assert solve('5 2 10 5\n8 1 11 7\n3 1 7 6\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
