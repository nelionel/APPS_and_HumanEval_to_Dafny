import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2 2\n') == '2\n'
    assert solve('5 4 7\n') == '1\n'
    assert solve('6 2 3\n') == '1\n'
    assert solve('2 1 2\n') == '1\n'
    assert solve('2 1 3\n') == '1\n'
    assert solve('2 1 10000\n') == '1\n'
    assert solve('12326 6163 2\n') == '1\n'
    assert solve('10000 2500 4\n') == '1\n'
    assert solve('100000 99999 4\n') == '1\n'
    assert solve('12351 1223 6\n') == '2\n'
    assert solve('100000 1 10000\n') == '2\n'
    assert solve('10028 13 10000\n') == '1\n'
    assert solve('100000 99999 2\n') == '1\n'
    assert solve('100000 99999 3\n') == '1\n'
    assert solve('100000 1 2\n') == '17\n'
    assert solve('100000 1 3\n') == '11\n'
    assert solve('100000 1 4\n') == '9\n'
    assert solve('100000 1 5\n') == '8\n'
    assert solve('100000 3125 2\n') == '5\n'
    assert solve('12628 1804 7\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
