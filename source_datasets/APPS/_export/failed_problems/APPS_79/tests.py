import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '2\n'
    assert solve('4\n') == '333333338\n'
    assert solve('3\n') == '2\n'
    assert solve('5\n') == '166666670\n'
    assert solve('6\n') == '500000006\n'
    assert solve('7\n') == '716666674\n'
    assert solve('8\n') == '476190482\n'
    assert solve('9\n') == '225000004\n'
    assert solve('10\n') == '567460324\n'
    assert solve('11\n') == '430555561\n'
    assert solve('12\n') == '318181823\n'
    assert solve('100000\n') == '534174612\n'
    assert solve('99991\n') == '434191575\n'
    assert solve('30030\n') == '723188569\n'
    assert solve('99594\n') == '166105505\n'
    assert solve('91402\n') == '347601361\n'
    assert solve('93493\n') == '606807336\n'
    assert solve('96917\n') == '838672461\n'
    assert solve('80555\n') == '409222861\n'
    print('OK')

if __name__ == '__main__':
    main()
