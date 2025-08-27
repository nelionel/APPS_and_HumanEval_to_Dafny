import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2\n') == '1 2\n'
    assert solve('4 4\n') == '40 41\n'
    assert solve('5 7\n') == '-1\n'
    assert solve('6 2\n') == '-1\n'
    assert solve('9 1\n') == '9 10\n'
    assert solve('1 1\n') == '10 11\n'
    assert solve('8 9\n') == '8 9\n'
    assert solve('9 8\n') == '-1\n'
    assert solve('9 9\n') == '90 91\n'
    assert solve('2 4\n') == '-1\n'
    assert solve('1 9\n') == '-1\n'
    assert solve('6 5\n') == '-1\n'
    assert solve('9 2\n') == '-1\n'
    assert solve('3 3\n') == '30 31\n'
    assert solve('8 8\n') == '80 81\n'
    assert solve('8 1\n') == '-1\n'
    assert solve('6 7\n') == '6 7\n'
    assert solve('9 2\n') == '-1\n'
    assert solve('3 2\n') == '-1\n'
    assert solve('2 1\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
