import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n') == '3\n'
    assert solve('5 2\n') == '2\n'
    assert solve('7 2\n') == '3\n'
    assert solve('2 1\n') == '2\n'
    assert solve('100000000000000 1\n') == '100000000000000\n'
    assert solve('100000000000000 99999999999999\n') == '50000000000001\n'
    assert solve('12 1\n') == '12\n'
    assert solve('12 5\n') == '8\n'
    assert solve('12 7\n') == '9\n'
    assert solve('12 11\n') == '7\n'
    assert solve('1117 1\n') == '1117\n'
    assert solve('1117 2\n') == '2\n'
    assert solve('1117 3\n') == '13\n'
    assert solve('1117 4\n') == '3\n'
    assert solve('1117 5\n') == '4\n'
    assert solve('1117 6\n') == '2\n'
    assert solve('1117 7\n') == '3\n'
    assert solve('1117 8\n') == '4\n'
    assert solve('1117 9\n') == '13\n'
    assert solve('1260 1259\n') == '631\n'
    print('OK')

if __name__ == '__main__':
    main()
