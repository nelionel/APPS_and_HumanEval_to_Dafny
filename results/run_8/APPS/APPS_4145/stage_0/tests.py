import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('20\n') == '23\n'
    assert solve('2\n') == '2\n'
    assert solve('99992\n') == '100003\n'
    assert solve('36\n') == '37\n'
    assert solve('30\n') == '31\n'
    assert solve('37\n') == '37\n'
    assert solve('89\n') == '89\n'
    assert solve('59\n') == '59\n'
    assert solve('64993\n') == '64997\n'
    assert solve('90371\n') == '90371\n'
    assert solve('92227\n') == '92227\n'
    assert solve('59054\n') == '59063\n'
    assert solve('56588\n') == '56591\n'
    assert solve('1130\n') == '1151\n'
    assert solve('1328\n') == '1361\n'
    assert solve('9552\n') == '9587\n'
    assert solve('15684\n') == '15727\n'
    assert solve('19610\n') == '19661\n'
    assert solve('31398\n') == '31469\n'
    assert solve('100000\n') == '100003\n'
    print('OK')

if __name__ == '__main__':
    main()
