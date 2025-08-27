import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 6\n') == '2\n'
    assert solve('4 5\n') == '3\n'
    assert solve('1 1\n') == '0\n'
    assert solve('3 3\n') == '2\n'
    assert solve('500000 500000\n') == '333333\n'
    assert solve('70 100\n') == '56\n'
    assert solve('5 12525\n') == '5\n'
    assert solve('10 5\n') == '5\n'
    assert solve('5 10\n') == '5\n'
    assert solve('0 0\n') == '0\n'
    assert solve('0 1\n') == '0\n'
    assert solve('1 0\n') == '0\n'
    assert solve('0 21233\n') == '0\n'
    assert solve('12523 0\n') == '0\n'
    assert solve('1231 1253\n') == '828\n'
    assert solve('500000 0\n') == '0\n'
    assert solve('1 500000\n') == '1\n'
    assert solve('250000 500000\n') == '250000\n'
    assert solve('500000 250000\n') == '250000\n'
    assert solve('33333 77777\n') == '33333\n'
    print('OK')

if __name__ == '__main__':
    main()
