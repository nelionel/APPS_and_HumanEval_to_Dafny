import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 6\n4 2\n') == '26'
    assert solve('10 10\n10 0\n') == '100'
    assert solve('87 87\n2 10\n') == '174'
    assert solve('1 11\n6 2\n') == '36'
    assert solve('100 10\n10 10\n') == '550'
    assert solve('1 1\n100 10\n') == '24600'
    assert solve('1 1\n5 1\n') == '9'
    assert solve('1 1\n5 2\n') == '13'
    assert solve('100 100\n100 0\n') == '10000'
    assert solve('100 100\n100 10\n') == '34500'
    assert solve('1 100\n100 1\n') == '5050'
    assert solve('1 100\n100 10\n') == '29305'
    assert solve('100 1\n100 1\n') == '5050'
    assert solve('100 1\n100 10\n') == '29305'
    assert solve('1 10\n2 10\n') == '11'
    assert solve('1 1\n2 1\n') == '2'
    assert solve('1 1\n2 10\n') == '2'
    assert solve('1 2\n2 1\n') == '3'
    assert solve('1 2\n2 10\n') == '3'
    assert solve('1 5\n3 2\n') == '9'
    print('OK')

if __name__ == '__main__':
    main()
