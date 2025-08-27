import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n') == '2 4\n'
    assert solve('64\n') == '8 8\n'
    assert solve('5\n') == '1 5\n'
    assert solve('999999\n') == '999 1001\n'
    assert solve('716539\n') == '97 7387\n'
    assert solve('1\n') == '1 1\n'
    assert solve('2\n') == '1 2\n'
    assert solve('3\n') == '1 3\n'
    assert solve('4\n') == '2 2\n'
    assert solve('6\n') == '2 3\n'
    assert solve('7\n') == '1 7\n'
    assert solve('9\n') == '3 3\n'
    assert solve('10\n') == '2 5\n'
    assert solve('11\n') == '1 11\n'
    assert solve('12\n') == '3 4\n'
    assert solve('15\n') == '3 5\n'
    assert solve('100\n') == '10 10\n'
    assert solve('101\n') == '1 101\n'
    assert solve('169\n') == '13 13\n'
    assert solve('179\n') == '1 179\n'
    print('OK')

if __name__ == '__main__':
    main()
