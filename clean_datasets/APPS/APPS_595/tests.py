import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2016\n') == '2044\n'
    assert solve('2000\n') == '2028\n'
    assert solve('50501\n') == '50507\n'
    assert solve('1000\n') == '1006\n'
    assert solve('1900\n') == '1906\n'
    assert solve('1899\n') == '1905\n'
    assert solve('99999\n') == '100010\n'
    assert solve('50000\n') == '50028\n'
    assert solve('99900\n') == '99906\n'
    assert solve('12345\n') == '12351\n'
    assert solve('1004\n') == '1032\n'
    assert solve('2100\n') == '2106\n'
    assert solve('1313\n') == '1319\n'
    assert solve('1872\n') == '1912\n'
    assert solve('2098\n') == '2110\n'
    assert solve('2072\n') == '2112\n'
    assert solve('2002\n') == '2013\n'
    assert solve('1179\n') == '1190\n'
    assert solve('2096\n') == '2108\n'
    assert solve('1096\n') == '1108\n'
    print('OK')

if __name__ == '__main__':
    main()
