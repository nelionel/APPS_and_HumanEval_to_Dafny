import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 4\n') == '45.0000000000\n'
    assert solve('12 21 10\n') == '89.7834636934\n'
    assert solve('3 1 8\n') == '4.2363947991\n'
    assert solve('100 100 1000000\n') == '0.0000000000\n'
    assert solve('100 100 1\n') == '89.9998854084\n'
    assert solve('22 75 24126\n') == '66.3790171829\n'
    assert solve('45 72 83481\n') == '53.8288157430\n'
    assert solve('47 29 44734\n') == '20.4206366709\n'
    assert solve('2 75 25\n') == '89.7453537677\n'
    assert solve('82 84 416241\n') == '28.3216596827\n'
    assert solve('56 32 30430\n') == '43.2962287317\n'
    assert solve('28 37 11105\n') == '59.9115059975\n'
    assert solve('39 18 23359\n') == '7.7168423353\n'
    assert solve('79 6 29018\n') == '1.9580634609\n'
    assert solve('68 68 313904\n') == '0.1924235310\n'
    print('OK')

if __name__ == '__main__':
    main()
