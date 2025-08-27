import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 0\n') == '0 0 1 1\n'
    assert solve('1 1\n') == '-1\n'
    assert solve('5 58\n') == '-1\n'
    assert solve('17 1000000000\n') == ''
    assert solve('17 262144\n') == ''
    assert solve('7 262143\n') == ''
    assert solve('17 262142\n') == ''
    assert solve('17 131072\n') == ''
    assert solve('17 131071\n') == ''
    assert solve('17 131070\n') == ''
    assert solve('17 65536\n') == ''
    assert solve('17 65535\n') == ''
    assert solve('17 65534\n') == ''
    assert solve('17 2\n') == ''
    assert solve('17 1\n') == ''
    assert solve('17 0\n') == ''
    assert solve('0 1000000000\n') == ''
    assert solve('0 2\n') == ''
    assert solve('0 1\n') == ''
    assert solve('0 0\n') == ''
    print('OK')

if __name__ == '__main__':
    main()
