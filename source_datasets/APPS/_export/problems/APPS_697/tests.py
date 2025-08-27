import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 2\n') == '0\n'
    assert solve('2 0\n') == '2\n'
    assert solve('2 2\n') == '5\n'
    assert solve('2000 2000\n') == '674532367\n'
    assert solve('0 0\n') == '0\n'
    assert solve('11 2\n') == '716\n'
    assert solve('1 4\n') == '1\n'
    assert solve('5 13\n') == '4048\n'
    assert solve('60 59\n') == '271173738\n'
    assert solve('27 16\n') == '886006554\n'
    assert solve('1134 1092\n') == '134680101\n'
    assert solve('756 1061\n') == '72270489\n'
    assert solve('953 1797\n') == '557692333\n'
    assert solve('76 850\n') == '103566263\n'
    assert solve('24 1508\n') == '540543518\n'
    assert solve('1087 1050\n') == '973930225\n'
    assert solve('149 821\n') == '64450770\n'
    assert solve('983 666\n') == '917123830\n'
    assert solve('45 1323\n') == '357852234\n'
    assert solve('1994 1981\n') == '596939902\n'
    print('OK')

if __name__ == '__main__':
    main()
