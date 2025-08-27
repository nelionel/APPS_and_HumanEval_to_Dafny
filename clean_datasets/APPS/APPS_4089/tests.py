import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == 'b\n'
    assert solve('27\n') == 'aa\n'
    assert solve('123456789\n') == 'jjddja\n'
    assert solve('475254\n') == 'zzzz\n'
    assert solve('321272406\n') == 'zzzzzz\n'
    assert solve('309391030\n') == 'yzzzzz\n'
    assert solve('321272416\n') == 'aaaaaaj\n'
    assert solve('308915777\n') == 'yyyyza\n'
    assert solve('308915776\n') == 'yyyyyz\n'
    assert solve('618306816\n') == 'azaaaaj\n'
    assert solve('999999999\n') == 'cfdgsxk\n'
    assert solve('1000000000\n') == 'cfdgsxl\n'
    assert solve('10010101\n') == 'uwmuw\n'
    assert solve('28\n') == 'ab\n'
    assert solve('500000000\n') == 'apbcvyf\n'
    assert solve('1\n') == 'a\n'
    assert solve('1000000001\n') == 'cfdgsxm\n'
    assert solve('333345678\n') == 'abakxwp\n'
    assert solve('1000000000000001\n') == 'gbdpxgrzxjm\n'
    assert solve('530000050000000\n') == 'csoypdctwnh\n'
    print('OK')

if __name__ == '__main__':
    main()
