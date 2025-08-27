import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 5\n') == '10\n'
    assert solve('100 100\n') == '10000\n'
    assert solve('1 1\n') == '1\n'
    assert solve('1 100\n') == '100\n'
    assert solve('100 1\n') == '100\n'
    assert solve('22 75\n') == '1650\n'
    assert solve('26 45\n') == '1170\n'
    assert solve('72 81\n') == '5832\n'
    assert solve('47 29\n') == '1363\n'
    assert solve('97 2\n') == '194\n'
    assert solve('75 25\n') == '1875\n'
    assert solve('82 84\n') == '6888\n'
    assert solve('17 56\n') == '952\n'
    print('OK')

if __name__ == '__main__':
    main()
