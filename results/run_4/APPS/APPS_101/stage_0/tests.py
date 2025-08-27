import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n2\n3\n') == 'YES\n2 1\n'
    assert solve('100\n25\n10\n') == 'YES\n0 10\n'
    assert solve('15\n4\n8\n') == 'NO\n'
    assert solve('9960594\n2551\n2557\n') == 'YES\n1951 1949\n'
    assert solve('10000000\n1\n1\n') == 'YES\n0 10000000\n'
    assert solve('9999999\n9999\n9999\n') == 'NO\n'
    assert solve('9963629\n2591\n2593\n') == 'YES\n635 3208\n'
    assert solve('1\n7\n8\n') == 'NO\n'
    assert solve('9963630\n2591\n2593\n') == 'YES\n1931 1913\n'
    assert solve('7516066\n1601\n4793\n') == 'YES\n4027 223\n'
    assert solve('6509546\n1607\n6221\n') == 'YES\n617 887\n'
    assert solve('2756250\n8783\n29\n') == 'YES\n21 88683\n'
    assert solve('7817510\n2377\n743\n') == 'YES\n560 8730\n'
    assert solve('6087210\n1583\n1997\n') == 'YES\n1070 2200\n'
    assert solve('4\n2\n2\n') == 'YES\n0 2\n'
    assert solve('7996960\n4457\n5387\n') == 'YES\n727 883\n'
    assert solve('7988988\n4021\n3169\n') == 'YES\n1789 251\n'
    assert solve('4608528\n9059\n977\n') == 'YES\n349 1481\n'
    assert solve('8069102\n2789\n47\n') == 'YES\n3 171505\n'
    assert solve('3936174\n4783\n13\n') == 'YES\n5 300943\n'
    print('OK')

if __name__ == '__main__':
    main()
