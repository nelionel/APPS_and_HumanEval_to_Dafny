import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n') == '6\n'
    assert solve('4 4\n') == '3\n'
    assert solve('7 3\n') == '1196\n'
    assert solve('31 8\n') == '64921457\n'
    assert solve('1 1\n') == '0\n'
    assert solve('10 2\n') == '141356\n'
    assert solve('33 22\n') == '804201731\n'
    assert solve('50 50\n') == '3\n'
    assert solve('1 2\n') == '1\n'
    assert solve('1 3\n') == '0\n'
    assert solve('2 1\n') == '0\n'
    assert solve('2 2\n') == '2\n'
    assert solve('2 3\n') == '1\n'
    assert solve('3 1\n') == '0\n'
    assert solve('3 3\n') == '3\n'
    assert solve('3 4\n') == '1\n'
    assert solve('4 1\n') == '0\n'
    assert solve('4 2\n') == '20\n'
    assert solve('4 3\n') == '15\n'
    assert solve('4 5\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
