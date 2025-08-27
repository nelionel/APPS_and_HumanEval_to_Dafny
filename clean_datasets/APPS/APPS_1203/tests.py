import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2\n') == '1.5000000000000\n'
    assert solve('3 5\n') == '2.6666666666667\n'
    assert solve('1 100\n') == '4999.5000000000000\n'
    assert solve('1 1000000\n') == '499999999999.5000000000000\n'
    assert solve('999999 1000000\n') == '1.0000005000005\n'
    assert solve('65634 756534\n') == '4327298.8938659839332\n'
    assert solve('1 2\n') == '1.5000000000000\n'
    assert solve('1 10\n') == '49.5000000000000\n'
    assert solve('5 9\n') == '5.6000000000000\n'
    assert solve('1 6\n') == '17.5000000000000\n'
    assert solve('213 480\n') == '434.3450704225352\n'
    assert solve('324 637\n') == '464.1867283950617\n'
    assert solve('61 464\n') == '1734.2213114754099\n'
    assert solve('117 485\n') == '946.7350427350427\n'
    assert solve('1395 6977\n') == '16750.0014336917557\n'
    assert solve('2115 5821\n') == '6952.9115839243495\n'
    assert solve('4666 8243\n') == '4948.0811187312474\n'
    assert solve('3510 4371\n') == '966.6012820512821\n'
    assert solve('882942 924458\n') == '42492.0427389341567\n'
    assert solve('7882 399082\n') == '10099233.4940370470285\n'
    print('OK')

if __name__ == '__main__':
    main()
