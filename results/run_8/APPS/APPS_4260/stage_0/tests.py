import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 3\n') == '2.6666666667\n'
    assert solve('99 1\n') == '99.0000000000\n'
    assert solve('1 100\n') == '0.0100000000\n'
    assert solve('22 75\n') == '0.2933333333\n'
    assert solve('26 45\n') == '0.5777777778\n'
    assert solve('72 81\n') == '0.8888888889\n'
    assert solve('1 94\n') == '0.0106382979\n'
    assert solve('95 1\n') == '95.0000000000\n'
    assert solve('93 3\n') == '31.0000000000\n'
    assert solve('1 1\n') == '1.0000000000\n'
    assert solve('100 1\n') == '100.0000000000\n'
    assert solve('100 17\n') == '5.8823529412\n'
    assert solve('56 100\n') == '0.5600000000\n'
    print('OK')

if __name__ == '__main__':
    main()
