import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('12 4\n') == '4\n'
    assert solve('20 15\n') == '0\n'
    assert solve('20 30\n') == '0\n'
    assert solve('100 100\n') == '0\n'
    assert solve('1 1\n') == '0\n'
    assert solve('99 49\n') == '1\n'
    assert solve('48 24\n') == '0\n'
    assert solve('22 75\n') == '0\n'
    assert solve('97 2\n') == '93\n'
    assert solve('75 25\n') == '25\n'
    assert solve('32 2\n') == '28\n'
    assert solve('28 37\n') == '0\n'
    assert solve('79 6\n') == '67\n'
    assert solve('40 68\n') == '0\n'
    assert solve('68 16\n') == '36\n'
    print('OK')

if __name__ == '__main__':
    main()
