import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 10\n') == '2\n'
    assert solve('2015 2015\n') == '1\n'
    assert solve('100 105\n') == '0\n'
    assert solve('72057594000000000 72057595000000000\n') == '26\n'
    assert solve('1 100\n') == '16\n'
    assert solve('1000000000000000000 1000000000000000000\n') == '0\n'
    assert solve('1 1000000000000000000\n') == '1712\n'
    assert solve('1 1\n') == '0\n'
    assert solve('1 2\n') == '1\n'
    assert solve('1 3\n') == '1\n'
    assert solve('1 4\n') == '1\n'
    assert solve('1 5\n') == '2\n'
    assert solve('1 6\n') == '3\n'
    assert solve('1 7\n') == '3\n'
    assert solve('2 2\n') == '1\n'
    assert solve('2 3\n') == '1\n'
    assert solve('2 4\n') == '1\n'
    assert solve('2 5\n') == '2\n'
    assert solve('2 6\n') == '3\n'
    assert solve('2 7\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
