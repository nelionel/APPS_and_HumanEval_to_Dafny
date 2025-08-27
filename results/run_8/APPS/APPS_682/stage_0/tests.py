import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3 1 6\n') == '2 1 3\n'
    assert solve('5 5 5 6\n') == '1 0 1\n'
    assert solve('1 1 8 8\n') == '2 1 7\n'
    assert solve('1 1 8 1\n') == '1 0 7\n'
    assert solve('1 1 1 8\n') == '1 0 7\n'
    assert solve('8 1 1 1\n') == '1 0 7\n'
    assert solve('8 1 1 8\n') == '2 1 7\n'
    assert solve('7 7 6 6\n') == '2 1 1\n'
    assert solve('8 1 8 8\n') == '1 0 7\n'
    assert solve('1 8 1 1\n') == '1 0 7\n'
    assert solve('1 8 8 1\n') == '2 1 7\n'
    assert solve('1 8 8 8\n') == '1 0 7\n'
    assert solve('8 8 1 1\n') == '2 1 7\n'
    assert solve('8 8 1 8\n') == '1 0 7\n'
    assert solve('8 8 8 1\n') == '1 0 7\n'
    assert solve('1 3 1 6\n') == '1 0 3\n'
    assert solve('1 3 1 4\n') == '1 0 1\n'
    assert solve('1 3 1 5\n') == '1 2 2\n'
    assert solve('3 3 2 4\n') == '2 1 1\n'
    assert solve('3 3 1 5\n') == '2 1 2\n'
    print('OK')

if __name__ == '__main__':
    main()
