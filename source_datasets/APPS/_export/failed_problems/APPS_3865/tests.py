import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '6\n'
    assert solve('3\n') == '6669\n'
    assert solve('10\n') == '-1\n'
    assert solve('1000\n') == '-1\n'
    assert solve('4\n') == '75\n'
    assert solve('5\n') == '-1\n'
    assert solve('6\n') == '8333333333333334\n'
    assert solve('7\n') == '14286\n'
    assert solve('8\n') == '125\n'
    assert solve('9\n') == '11111111111111111111111111111111111111111111111111111111111111111111111111111112\n'
    assert solve('11\n') == '1818181818181818181818181819009091009091\n'
    assert solve('12\n') == '58333333333333333333333333333333333333333333333333333333333334009175\n'
    assert solve('13\n') == '307692307692307692307692307692307692307692307693008540\n'
    assert solve('14\n') == '6428571428571428571428571428571428571428571428571428571428572007145\n'
    assert solve('15\n') == '4666666666666666666666666666666666667006674006668\n'
    assert solve('16\n') == '-1\n'
    assert solve('32\n') == '-1\n'
    assert solve('64\n') == '-1\n'
    assert solve('128\n') == '-1\n'
    assert solve('256\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
