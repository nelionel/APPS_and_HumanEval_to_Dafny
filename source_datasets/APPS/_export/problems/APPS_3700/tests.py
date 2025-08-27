import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 5\n') == '2\n'
    assert solve('8 15\n') == '1\n'
    assert solve('7 20\n') == '0\n'
    assert solve('1000000000000 1000000000001\n') == '500000000000\n'
    assert solve('1 1\n') == '0\n'
    assert solve('44999999999177 100000000000000\n') == '0\n'
    assert solve('100000000000000 100000000000000\n') == '49999999999999\n'
    assert solve('100000000000 130000000001\n') == '35000000000\n'
    assert solve('99999999999999 65536\n') == '32767\n'
    assert solve('1010101010 1010101010\n') == '505050504\n'
    assert solve('100000000000000 99999999999999\n') == '49999999999999\n'
    assert solve('1 2\n') == '0\n'
    assert solve('1 3\n') == '0\n'
    assert solve('1 4\n') == '0\n'
    assert solve('1 5\n') == '0\n'
    assert solve('1 6\n') == '0\n'
    assert solve('1 7\n') == '0\n'
    assert solve('1 8\n') == '0\n'
    assert solve('2 1\n') == '0\n'
    assert solve('2 2\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
