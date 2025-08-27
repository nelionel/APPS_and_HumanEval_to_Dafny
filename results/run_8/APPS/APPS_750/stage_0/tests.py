import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n') == '10\n'
    assert solve('15 6\n') == '38\n'
    assert solve('1 1\n') == '15\n'
    assert solve('100000000 1\n') == '1500000000\n'
    assert solve('1 100000000\n') == '3\n'
    assert solve('96865066 63740710\n') == '25\n'
    assert solve('58064619 65614207\n') == '15\n'
    assert solve('31115339 39163052\n') == '13\n'
    assert solve('14231467 12711896\n') == '18\n'
    assert solve('92314891 81228036\n') == '19\n'
    assert solve('75431019 54776881\n') == '22\n'
    assert solve('48481739 28325725\n') == '27\n'
    assert solve('99784030 7525\n') == '198906\n'
    assert solve('72834750 9473\n') == '115332\n'
    assert solve('55950878 8318\n') == '100898\n'
    assert solve('34034303 7162\n') == '71283\n'
    assert solve('17150431 3302\n') == '77910\n'
    assert solve('90201151 4851\n') == '278916\n'
    assert solve('73317279 991\n') == '1109749\n'
    assert solve('51400703 5644\n') == '136609\n'
    print('OK')

if __name__ == '__main__':
    main()
