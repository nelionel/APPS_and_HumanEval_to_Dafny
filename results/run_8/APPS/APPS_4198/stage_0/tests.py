import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 7 100\n') == '9\n'
    assert solve('2 1 100000000000\n') == '1000000000\n'
    assert solve('1000000000 1000000000 100\n') == '0\n'
    assert solve('1234 56789 314159265\n') == '254309\n'
    assert solve('450968417 430302156 443135970740411047\n') == '982631931\n'
    assert solve('161735902 880895728 149294947726596926\n') == '923078537\n'
    assert solve('18 395432867 10840610026\n') == '404539679\n'
    assert solve('1000000000 1000000000 1000000000000000000\n') == '999999991\n'
    assert solve('303238506 317063340 303238508894523551\n') == '999999999\n'
    assert solve('773361868 125660016 773361869833880887\n') == '1000000000\n'
    assert solve('839296263 462224593 839296268591205063\n') == '1000000000\n'
    assert solve('384836991 191890310 91047313\n') == '0\n'
    assert solve('782177068 404011431 1793399970\n') == '1\n'
    assert solve('158260522 877914575 95341911207213895\n') == '602436426\n'
    assert solve('861648772 623690081 373898227519486753\n') == '433933447\n'
    assert solve('5 826766933 11100722310\n') == '731963982\n'
    print('OK')

if __name__ == '__main__':
    main()
