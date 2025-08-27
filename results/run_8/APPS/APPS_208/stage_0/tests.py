import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 0 0 1\n') == '1 0 1 1\n'
    assert solve('0 0 1 1\n') == '0 1 1 0\n'
    assert solve('0 0 1 2\n') == '-1\n'
    assert solve('-100 -100 100 100\n') == '-100 100 100 -100\n'
    assert solve('-100 -100 99 100\n') == '-1\n'
    assert solve('0 -100 0 100\n') == '200 -100 200 100\n'
    assert solve('27 -74 27 74\n') == '175 -74 175 74\n'
    assert solve('0 1 2 3\n') == '0 3 2 1\n'
    assert solve('-100 100 100 -100\n') == '-100 -100 100 100\n'
    assert solve('-100 -100 -100 100\n') == '100 -100 100 100\n'
    assert solve('100 100 100 -100\n') == '300 100 300 -100\n'
    assert solve('100 -100 -100 -100\n') == '100 100 -100 100\n'
    assert solve('-100 100 100 100\n') == '-100 300 100 300\n'
    assert solve('0 1 0 0\n') == '1 1 1 0\n'
    assert solve('1 1 0 0\n') == '1 0 0 1\n'
    assert solve('0 0 1 0\n') == '0 1 1 1\n'
    assert solve('1 0 0 1\n') == '1 1 0 0\n'
    assert solve('1 0 1 1\n') == '2 0 2 1\n'
    assert solve('1 1 0 1\n') == '1 2 0 2\n'
    assert solve('15 -9 80 -9\n') == '15 56 80 56\n'
    print('OK')

if __name__ == '__main__':
    main()
