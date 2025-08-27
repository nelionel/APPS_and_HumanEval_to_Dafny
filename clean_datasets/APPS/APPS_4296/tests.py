import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 7 9\n') == 'win\n'
    assert solve('13 7 2\n') == 'bust\n'
    assert solve('13 13 13\n') == 'bust\n'
    assert solve('1 1 1\n') == 'win\n'
    assert solve('7 3 8\n') == 'win\n'
    assert solve('2 3 3\n') == 'win\n'
    assert solve('9 1 11\n') == 'win\n'
    assert solve('5 13 3\n') == 'win\n'
    assert solve('1 10 11\n') == 'bust\n'
    assert solve('11 6 5\n') == 'bust\n'
    assert solve('6 13 10\n') == 'bust\n'
    assert solve('13 4 7\n') == 'bust\n'
    print('OK')

if __name__ == '__main__':
    main()
