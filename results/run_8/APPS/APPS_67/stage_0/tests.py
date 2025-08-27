import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 7 0\n') == '-'
    assert solve('2 0 1\n') == '+'
    assert solve('1 1 0\n') == '0'
    assert solve('0 0 1\n') == '?'
    assert solve('12 1 11\n') == '?'
    assert solve('22 99 77\n') == '?'
    assert solve('28 99 70\n') == '-'
    assert solve('73 29 43\n') == '+'
    assert solve('100 100 100\n') == '?'
    assert solve('1 0 1\n') == '?'
    assert solve('5 7 1\n') == '-'
    assert solve('13 6 8\n') == '?'
    assert solve('94 37 25\n') == '+'
    assert solve('45 0 44\n') == '+'
    assert solve('62 56 5\n') == '+'
    assert solve('88 88 0\n') == '0'
    assert solve('1 1 1\n') == '?'
    assert solve('0 0 0\n') == '0'
    assert solve('0 100 0\n') == '-'
    assert solve('0 0 100\n') == '?'
    print('OK')

if __name__ == '__main__':
    main()
