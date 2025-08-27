import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 1 2\n') == 'Second\n'
    assert solve('2 1 1 1\n') == 'First\n'
    assert solve('5 7 4 1\n') == 'Second\n'
    assert solve('5 7 1 4\n') == 'Second\n'
    assert solve('5 7 10 10\n') == 'Second\n'
    assert solve('5 7 1 10\n') == 'Second\n'
    assert solve('1 1 1 1\n') == 'Second\n'
    assert solve('50 50 50 50\n') == 'Second\n'
    assert solve('50 49 1 2\n') == 'First\n'
    assert solve('50 48 3 1\n') == 'First\n'
    assert solve('48 50 12 11\n') == 'Second\n'
    assert solve('49 50 11 12\n') == 'Second\n'
    assert solve('49 49 4 1\n') == 'Second\n'
    assert solve('49 49 3 3\n') == 'Second\n'
    assert solve('1 50 1 50\n') == 'Second\n'
    assert solve('1 50 50 50\n') == 'Second\n'
    assert solve('50 1 1 1\n') == 'First\n'
    assert solve('50 1 1 50\n') == 'First\n'
    assert solve('32 31 10 9\n') == 'First\n'
    assert solve('32 4 17 3\n') == 'First\n'
    print('OK')

if __name__ == '__main__':
    main()
