import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2919\n') == '3719\n'
    assert solve('22 3051\n') == '3051\n'
    assert solve('1 4111\n') == '5011\n'
    assert solve('100 4111\n') == '4111\n'
    assert solve('9 3141\n') == '3241\n'
    assert solve('10 3141\n') == '3141\n'
    assert solve('11 3141\n') == '3141\n'
    assert solve('10 0\n') == '0\n'
    assert solve('3 1741\n') == '2441\n'
    assert solve('7 3909\n') == '4209\n'
    print('OK')

if __name__ == '__main__':
    main()
