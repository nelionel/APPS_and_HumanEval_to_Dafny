import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2 1001\n') == '1369\n'
    assert solve('1000 2 16\n') == '6\n'
    assert solve('10000000000 10 99959\n') == '492443256176507\n'
    assert solve('1 100 101\n') == '100\n'
    assert solve('9999999999 0 1\n') == '0\n'
    assert solve('9999999999 1 99999\n') == '9999999999\n'
    assert solve('10000000000 99201 99975\n') == '992010000000000\n'
    assert solve('40000 2 99707\n') == '1985322059\n'
    assert solve('9999999990 2 99707\n') == '497374957666942\n'
    assert solve('9999999994 19 98999\n') == '489934858199549\n'
    assert solve('10000000000 5 98663\n') == '490934927291986\n'
    assert solve('9999999995 82382 99996\n') == '309280000028478\n'
    assert solve('9999999997 38566 99996\n') == '309280000067758\n'
    assert solve('9999999999 91639 99996\n') == '463120000035189\n'
    assert solve('260522 2638 14575\n') == '1519969927\n'
    assert solve('979445 46962 48772\n') == '25357835346\n'
    assert solve('933447 4169 90629\n') == '45037475153\n'
    assert solve('47202 6449 7775\n') == '151330775\n'
    assert solve('963982 2176 4784\n') == '2143897296\n'
    assert solve('8376384666 27793 31932\n') == '134561010281898\n'
    print('OK')

if __name__ == '__main__':
    main()
