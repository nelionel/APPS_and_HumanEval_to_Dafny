import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 5\n') == '3 0 3\n'
    assert solve('2 4\n') == '2 1 3\n'
    assert solve('5 3\n') == '2 1 3\n'
    assert solve('1 6\n') == '3 0 3\n'
    assert solve('5 1\n') == '3 1 2\n'
    assert solve('6 3\n') == '2 0 4\n'
    assert solve('2 3\n') == '2 0 4\n'
    assert solve('5 6\n') == '5 0 1\n'
    assert solve('4 4\n') == '0 6 0\n'
    assert solve('1 1\n') == '0 6 0\n'
    assert solve('6 4\n') == '1 1 4\n'
    assert solve('1 4\n') == '2 0 4\n'
    assert solve('5 5\n') == '0 6 0\n'
    assert solve('4 5\n') == '4 0 2\n'
    assert solve('4 3\n') == '3 0 3\n'
    assert solve('1 5\n') == '2 1 3\n'
    assert solve('6 5\n') == '1 0 5\n'
    assert solve('2 2\n') == '0 6 0\n'
    assert solve('1 3\n') == '1 1 4\n'
    assert solve('3 6\n') == '4 0 2\n'
    print('OK')

if __name__ == '__main__':
    main()
