import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10 5\n') == '2\n'
    assert solve('6 12\n') == '4\n'
    assert solve('5 13\n') == '0\n'
    assert solve('1 1\n') == '1\n'
    assert solve('2 1\n') == '1\n'
    assert solve('100000 1\n') == '1\n'
    assert solve('1 1000000000\n') == '0\n'
    assert solve('100000 1000000000\n') == '16\n'
    assert solve('100000 362880\n') == '154\n'
    assert solve('1 4\n') == '0\n'
    assert solve('9 12\n') == '4\n'
    assert solve('10 123\n') == '0\n'
    assert solve('9551 975275379\n') == '0\n'
    assert solve('17286 948615687\n') == '0\n'
    assert solve('58942 936593001\n') == '0\n'
    assert solve('50000 989460910\n') == '4\n'
    assert solve('22741 989460910\n') == '0\n'
    assert solve('22740 989460910\n') == '0\n'
    assert solve('100000 989460910\n') == '4\n'
    assert solve('100000 98280\n') == '128\n'
    print('OK')

if __name__ == '__main__':
    main()
