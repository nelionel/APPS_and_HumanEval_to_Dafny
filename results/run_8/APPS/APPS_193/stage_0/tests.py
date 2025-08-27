import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2\n3 4\n') == '0.2000000000\n'
    assert solve('1 0\n0 1\n') == '0.5000000000\n'
    assert solve('1000000000 0\n0 1000000000\n') == '500000000.0000000000\n'
    assert solve('8205 9482\n11 -63\n') == '35.0198432832\n'
    assert solve('0 0\n0 0\n') == '0.0000000000\n'
    assert solve('1000000000 -1000000000\n1000000000 1000000000\n') == '1000000000.0000000000\n'
    assert solve('1000000000 1000000000\n1000000000 -1000000000\n') == '1000000000.0000000000\n'
    assert solve('-1 -1\n1 0\n') == '0.3333333333\n'
    assert solve('5 2\n-15 -6\n') == '0.0000000000\n'
    assert solve('2 -5\n-3 2\n') == '0.9166666667\n'
    assert solve('-5 -2\n-1 -3\n') == '1.1818181818\n'
    assert solve('-5 8\n1 6\n') == '2.1111111111\n'
    assert solve('1 3\n3 2\n') == '0.7777777778\n'
    assert solve('-42 63\n77 -32\n') == '16.3878504673\n'
    assert solve('91 -7\n-21 91\n') == '38.7333333333\n'
    assert solve('-67 -77\n-56 -75\n') == '2.5927272727\n'
    assert solve('-26 53\n-48 -89\n') == '29.6219512195\n'
    assert solve('97 -934\n-707 184\n') == '334.2819979188\n'
    assert solve('689 412\n-794 -421\n') == '16.0012953368\n'
    assert solve('-718 -387\n972 972\n') == '105.5204985241\n'
    print('OK')

if __name__ == '__main__':
    main()
