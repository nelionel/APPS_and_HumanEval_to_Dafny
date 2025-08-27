import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n') == '0\n'
    assert solve('7 5\n') == '10\n'
    assert solve('6 6\n') == '10\n'
    assert solve('0 0\n') == '10\n'
    assert solve('0 1\n') == '0\n'
    assert solve('9 9\n') == '10\n'
    assert solve('8 9\n') == '0\n'
    assert solve('1 1\n') == '10\n'
    assert solve('6 0\n') == '10\n'
    assert solve('6 5\n') == '10\n'
    assert solve('8 9\n') == '0\n'
    assert solve('5 7\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
