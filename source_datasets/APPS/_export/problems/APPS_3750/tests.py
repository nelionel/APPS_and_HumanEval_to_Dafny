import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11 11 5\n') == '1\n'
    assert solve('11 2 3\n') == '-1\n'
    assert solve('1 5 9\n') == '14\n'
    assert solve('2 3 3\n') == '2\n'
    assert solve('1 1000000000 1000000000\n') == '2000000000\n'
    assert solve('2 3 5\n') == '3\n'
    assert solve('1000000000 1000000000 1000000000\n') == '2\n'
    assert solve('1 0 1\n') == '1\n'
    assert solve('101 99 97\n') == '-1\n'
    assert solve('1000000000 0 1\n') == '-1\n'
    assert solve('137 137 136\n') == '1\n'
    assert solve('255 255 255\n') == '2\n'
    assert solve('1 0 1000000000\n') == '1000000000\n'
    assert solve('123 456 789\n') == '9\n'
    assert solve('666666 6666666 666665\n') == '-1\n'
    assert solve('1000000000 999999999 999999999\n') == '-1\n'
    assert solve('100000000 100000001 99999999\n') == '-1\n'
    assert solve('3 2 1000000000\n') == '-1\n'
    assert solve('999999999 1000000000 999999998\n') == '-1\n'
    assert solve('12938621 192872393 102739134\n') == '21\n'
    print('OK')

if __name__ == '__main__':
    main()
