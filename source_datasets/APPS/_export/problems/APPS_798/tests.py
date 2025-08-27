import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 2\n') == '0 1 1\n'
    assert solve('3 4 5\n') == '1 3 2\n'
    assert solve('4 1 1\n') == 'Impossible\n'
    assert solve('1 1 1\n') == 'Impossible\n'
    assert solve('1000000 1000000 1000000\n') == '500000 500000 500000\n'
    assert solve('3 11 8\n') == '3 8 0\n'
    assert solve('8 5 12\n') == 'Impossible\n'
    assert solve('1000000 500000 1\n') == 'Impossible\n'
    assert solve('1000000 500000 2\n') == 'Impossible\n'
    assert solve('2 2 2\n') == '1 1 1\n'
    assert solve('3 3 3\n') == 'Impossible\n'
    assert solve('4 4 4\n') == '2 2 2\n'
    assert solve('2 4 2\n') == '2 2 0\n'
    assert solve('10 5 14\n') == 'Impossible\n'
    assert solve('10 5 15\n') == '0 5 10\n'
    assert solve('10 4 16\n') == 'Impossible\n'
    assert solve('3 3 6\n') == '0 3 3\n'
    assert solve('9 95 90\n') == '7 88 2\n'
    assert solve('3 5 8\n') == '0 5 3\n'
    assert solve('5 8 13\n') == '0 8 5\n'
    print('OK')

if __name__ == '__main__':
    main()
