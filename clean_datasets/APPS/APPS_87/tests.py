import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 7\n') == '6\n'
    assert solve('1 1\n') == '5\n'
    assert solve('11 6\n') == '5\n'
    assert solve('2 7\n') == '5\n'
    assert solve('2 1\n') == '4\n'
    assert solve('8 6\n') == '6\n'
    assert solve('1 1\n') == '5\n'
    assert solve('1 2\n') == '5\n'
    assert solve('1 3\n') == '5\n'
    assert solve('1 4\n') == '5\n'
    assert solve('1 5\n') == '5\n'
    assert solve('1 6\n') == '6\n'
    assert solve('1 7\n') == '6\n'
    assert solve('2 1\n') == '4\n'
    assert solve('2 2\n') == '5\n'
    assert solve('2 3\n') == '5\n'
    assert solve('2 4\n') == '5\n'
    assert solve('2 5\n') == '5\n'
    assert solve('2 6\n') == '5\n'
    assert solve('2 7\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
