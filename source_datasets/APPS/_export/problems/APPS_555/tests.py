import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('27\n') == '22\n'
    assert solve('4545\n') == '4444\n'
    assert solve('1\n') == '1\n'
    assert solve('9\n') == '9\n'
    assert solve('8772\n') == '1222\n'
    assert solve('81\n') == '11\n'
    assert solve('71723447\n') == '21223442\n'
    assert solve('91730629\n') == '91230320\n'
    assert solve('420062703497\n') == '420032203402\n'
    assert solve('332711047202\n') == '332211042202\n'
    assert solve('3395184971407775\n') == '3304114021402224\n'
    assert solve('8464062628894325\n') == '1434032321104324\n'
    assert solve('164324828731963982\n') == '134324121231033012\n'
    assert solve('384979173822804784\n') == '314020123122104214\n'
    assert solve('41312150450968417\n') == '41312140440031412\n'
    assert solve('2156\n') == '2143\n'
    assert solve('1932\n') == '1032\n'
    assert solve('5902\n') == '4002\n'
    assert solve('5728\n') == '4221\n'
    assert solve('8537\n') == '1432\n'
    print('OK')

if __name__ == '__main__':
    main()
