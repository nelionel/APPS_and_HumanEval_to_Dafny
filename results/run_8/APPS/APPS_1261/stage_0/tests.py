import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '1 1 3 '
    assert solve('2\n') == '1 2 '
    assert solve('1\n') == '1 '
    assert solve('4\n') == '1 1 2 4 '
    assert solve('5\n') == '1 1 1 2 4 '
    assert solve('6\n') == '1 1 1 2 2 6 '
    assert solve('7\n') == '1 1 1 1 2 2 6 '
    assert solve('8\n') == '1 1 1 1 2 2 4 8 '
    assert solve('9\n') == '1 1 1 1 1 2 2 4 8 '
    assert solve('10\n') == '1 1 1 1 1 2 2 2 4 8 '
    assert solve('11\n') == '1 1 1 1 1 1 2 2 2 4 8 '
    assert solve('12\n') == '1 1 1 1 1 1 2 2 2 4 4 12 '
    assert solve('13\n') == '1 1 1 1 1 1 1 2 2 2 4 4 12 '
    assert solve('14\n') == '1 1 1 1 1 1 1 2 2 2 2 4 4 12 '
    assert solve('15\n') == '1 1 1 1 1 1 1 1 2 2 2 2 4 4 12 '
    assert solve('16\n') == '1 1 1 1 1 1 1 1 2 2 2 2 4 4 8 16 '
    assert solve('17\n') == '1 1 1 1 1 1 1 1 1 2 2 2 2 4 4 8 16 '
    assert solve('18\n') == '1 1 1 1 1 1 1 1 1 2 2 2 2 2 4 4 8 16 '
    assert solve('19\n') == '1 1 1 1 1 1 1 1 1 1 2 2 2 2 2 4 4 8 16 '
    assert solve('20\n') == '1 1 1 1 1 1 1 1 1 1 2 2 2 2 2 4 4 4 8 16 '
    print('OK')

if __name__ == '__main__':
    main()
