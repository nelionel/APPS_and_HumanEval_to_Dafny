import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 6 2\n') == '2\n'
    assert solve('3 10 3\n') == '4\n'
    assert solve('3 6 1\n') == '3\n'
    assert solve('3 3 3\n') == '1\n'
    assert solve('1 1 1\n') == '1\n'
    assert solve('1 1000000000 1\n') == '1000000000\n'
    assert solve('100 1000000000 20\n') == '10000034\n'
    assert solve('1000 1000 994\n') == '1\n'
    assert solve('100000000 200000000 54345\n') == '10001\n'
    assert solve('1000000000 1000000000 1\n') == '1\n'
    assert solve('1000000000 1000000000 1000000000\n') == '1\n'
    assert solve('1000000000 1000000000 500000000\n') == '1\n'
    assert solve('1000 1000 3\n') == '1\n'
    assert solve('100000000 200020000 54345\n') == '10001\n'
    assert solve('100 108037 18\n') == '1115\n'
    assert solve('100000000 200020001 54345\n') == '10002\n'
    assert solve('200 6585 2\n') == '112\n'
    assert solve('30000 30593 5980\n') == '25\n'
    assert solve('40000 42107 10555\n') == '46\n'
    assert solve('50003 50921 192\n') == '31\n'
    print('OK')

if __name__ == '__main__':
    main()
