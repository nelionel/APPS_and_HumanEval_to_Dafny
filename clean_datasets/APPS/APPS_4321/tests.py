import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('512 4\n') == '50\n'
    assert solve('1000000000 9\n') == '1\n'
    assert solve('131203 11\n') == '12\n'
    assert solve('999999999 50\n') == '9999\n'
    assert solve('999999999 49\n') == '99990\n'
    assert solve('131203 9\n') == '130\n'
    assert solve('900000000 16\n') == '1\n'
    assert solve('909090909 50\n') == '3\n'
    assert solve('1001 2\n') == '100\n'
    assert solve('5 2\n') == '3\n'
    assert solve('2 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
