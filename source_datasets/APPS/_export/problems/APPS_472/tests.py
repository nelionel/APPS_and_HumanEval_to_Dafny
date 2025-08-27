import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '1\n'
    assert solve('110\n') == '10\n'
    assert solve('4\n') == '-1\n'
    assert solve('8\n') == '2\n'
    assert solve('10000000100000000\n') == '100000000\n'
    assert solve('10000006999999929\n') == '99999999\n'
    assert solve('172541340\n') == '13131\n'
    assert solve('172580744\n') == '13132\n'
    assert solve('10000100000\n') == '100000\n'
    assert solve('1000001000000\n') == '1000000\n'
    assert solve('100000010000000\n') == '10000000\n'
    assert solve('425\n') == '17\n'
    assert solve('1085\n') == '31\n'
    assert solve('4296409065\n') == '65535\n'
    assert solve('9211004165221796\n') == '95973949\n'
    assert solve('1245131330556680\n') == '35286397\n'
    assert solve('40000000400000000\n') == '200000000\n'
    assert solve('90000000900000000\n') == '300000000\n'
    assert solve('160000001600000000\n') == '400000000\n'
    assert solve('250000002500000000\n') == '500000000\n'
    print('OK')

if __name__ == '__main__':
    main()
