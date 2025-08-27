import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n500 600\n') == 'OK\n'
    assert solve('4\n5 7\n') == 'NG\n'
    assert solve('1\n11 11\n') == 'OK\n'
    assert solve('1000\n1 999\n') == 'NG\n'
    assert solve('1000\n2 1000\n') == 'OK\n'
    assert solve('279\n691 872\n') == 'OK\n'
    assert solve('379\n400 757\n') == 'NG\n'
    assert solve('17\n629 629\n') == 'OK\n'
    assert solve('48\n888 912\n') == 'OK\n'
    assert solve('23\n391 404\n') == 'OK\n'
    assert solve('5\n178 183\n') == 'OK\n'
    assert solve('2\n1 1\n') == 'NG\n'
    assert solve('166\n54 126\n') == 'NG\n'
    print('OK')

if __name__ == '__main__':
    main()
