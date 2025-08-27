import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('24 0\n') == '2\n'
    assert solve('24 1\n') == '3\n'
    assert solve('24 -1\n') == '4\n'
    assert solve('4 -7\n') == '2\n'
    assert solve('1 1\n') == '-1\n'
    assert solve('10 7\n') == '-1\n'
    assert solve('3 -179\n') == '5\n'
    assert solve('12345678 -123\n') == '12\n'
    assert solve('1000000000 1000\n') == '16\n'
    assert solve('1 0\n') == '1\n'
    assert solve('1 -1\n') == '1\n'
    assert solve('536870912 0\n') == '1\n'
    assert solve('536870911 0\n') == '29\n'
    assert solve('1 -1000\n') == '8\n'
    assert solve('100500 -179\n') == '8\n'
    assert solve('1000000000 -1000\n') == '14\n'
    assert solve('536870812 1\n') == '24\n'
    assert solve('536870812 -1\n') == '26\n'
    assert solve('1 1000\n') == '-1\n'
    assert solve('1001 1000\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
