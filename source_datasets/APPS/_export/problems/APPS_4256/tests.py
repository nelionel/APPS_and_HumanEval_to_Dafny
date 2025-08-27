import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 11 4\n') == '4\n'
    assert solve('3 9 5\n') == '3\n'
    assert solve('100 1 10\n') == '0\n'
    assert solve('51 90 3\n') == '1\n'
    assert solve('1 100 99\n') == '99\n'
    assert solve('5 49 10\n') == '9\n'
    assert solve('8 64 9\n') == '8\n'
    assert solve('100 100 100\n') == '1\n'
    assert solve('4 99 23\n') == '23\n'
    assert solve('11 66 5\n') == '5\n'
    assert solve('3 86 28\n') == '28\n'
    assert solve('2 1 100\n') == '0\n'
    assert solve('1 100 100\n') == '100\n'
    print('OK')

if __name__ == '__main__':
    main()
