import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 1\n') == '17\n'
    assert solve('4 2 2\n') == '1227\n'
    assert solve('1000 1000 1000\n') == '261790852\n'
    assert solve('1 2 5\n') == '5709\n'
    assert solve('1 1000 1000\n') == '888387810\n'
    assert solve('999 998 997\n') == '905651460\n'
    assert solve('50 50 328\n') == '44217330\n'
    assert solve('1000 12 17\n') == '983093916\n'
    assert solve('1 10 100\n') == '677568466\n'
    assert solve('787 554 337\n') == '721998125\n'
    assert solve('143 679 749\n') == '220778659\n'
    assert solve('1000 33 1000\n') == '424873906\n'
    assert solve('1000 1000 52\n') == '272490307\n'
    assert solve('300000 300000 300000\n') == '415274335\n'
    assert solve('123321 287789 256654\n') == '507348047\n'
    assert solve('279137 267995 37465\n') == '823273317\n'
    assert solve('179346 266666 12\n') == '250443275\n'
    assert solve('12 233333 287444\n') == '790793254\n'
    assert solve('298865 299673 299514\n') == '652837961\n'
    assert solve('299983 299972 299996\n') == '314613460\n'
    print('OK')

if __name__ == '__main__':
    main()
