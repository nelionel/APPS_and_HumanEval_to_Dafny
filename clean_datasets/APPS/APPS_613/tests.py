import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 2\n') == '2\n'
    assert solve('2 3 3\n') == '1\n'
    assert solve('1 1 1\n') == 'inf\n'
    assert solve('3 5 10\n') == '0\n'
    assert solve('2 3 1000000000000000000\n') == '0\n'
    assert solve('7 8 9\n') == '1\n'
    assert solve('8 10 11\n') == '0\n'
    assert solve('5 30 930\n') == '1\n'
    assert solve('3 3 3\n') == '2\n'
    assert solve('1 5 5\n') == '1\n'
    assert solve('1 2 2\n') == '1\n'
    assert solve('1 2 5\n') == '1\n'
    assert solve('1 2 4\n') == '1\n'
    assert solve('1000000000000000000 1000000000000000000 1000000000000000000\n') == '2\n'
    assert solve('1 125 15625\n') == '1\n'
    assert solve('1000000000000 1000000000000000 1000000000000000000\n') == '1\n'
    assert solve('5 2 2\n') == '1\n'
    assert solve('1 3 6561\n') == '1\n'
    assert solve('3 6 5\n') == '0\n'
    assert solve('1 5 625\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
