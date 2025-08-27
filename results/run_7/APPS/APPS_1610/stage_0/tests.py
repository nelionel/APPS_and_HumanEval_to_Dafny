import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n') == '1 5 2 4 3\n'
    assert solve('3 0\n') == '1 2 3\n'
    assert solve('3 2\n') == '3 2 1\n'
    assert solve('1 0\n') == '1\n'
    assert solve('2 0\n') == '1 2\n'
    assert solve('2 1\n') == '2 1\n'
    assert solve('10 4\n') == '10 9 8 7 1 2 3 4 5 6\n'
    assert solve('6 3\n') == '6 5 4 1 2 3\n'
    assert solve('1 0\n') == '1\n'
    assert solve('4 0\n') == '1 2 3 4\n'
    assert solve('4 1\n') == '4 1 2 3\n'
    assert solve('4 2\n') == '4 3 1 2\n'
    assert solve('4 3\n') == '4 3 2 1\n'
    assert solve('3 1\n') == '3 1 2\n'
    print('OK')

if __name__ == '__main__':
    main()
