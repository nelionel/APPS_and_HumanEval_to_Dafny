import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n17 18\n15 24\n12 15\n') == '2\n'
    assert solve('2\n10 16\n7 17\n') == '-1\n'
    assert solve('5\n90 108\n45 105\n75 40\n165 175\n33 30\n') == '3\n'
    assert solve('1\n10 9\n') == '2\n'
    assert solve('2\n2 2\n3 3\n') == '-1\n'
    assert solve('3\n5 15\n125 3\n3 3\n') == '3\n'
    assert solve('2\n1999999973 1999999943\n1999999973 1999999943\n') == '1999999943\n'
    assert solve('2\n21 35\n33 65\n') == '3\n'
    assert solve('1\n1000000007 998244353\n') == '998244353\n'
    assert solve('1\n999999733 999999733\n') == '999999733\n'
    assert solve('3\n6 35\n10 21\n5 5\n') == '5\n'
    assert solve('3\n25 15\n125 375\n3 3\n') == '3\n'
    assert solve('2\n1000000007 1000000007\n1000000007 1000000007\n') == '1000000007\n'
    assert solve('2\n11 11\n22 22\n') == '11\n'
    assert solve('2\n3 5\n6 7\n') == '3\n'
    assert solve('3\n6 35\n10 21\n2 2\n') == '2\n'
    assert solve('1\n998244353 998244353\n') == '998244353\n'
    assert solve('3\n6 6\n3 2\n2 2\n') == '2\n'
    assert solve('3\n3 4\n5 6\n7 2\n') == '2\n'
    assert solve('2\n1900000043 1900000043\n1900000043 1900000043\n') == '1900000043\n'
    print('OK')

if __name__ == '__main__':
    main()
