import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('120 51840\n') == '7\n'
    assert solve('42 42\n') == '0\n'
    assert solve('48 72\n') == '-1\n'
    assert solve('1 1\n') == '0\n'
    assert solve('1 2\n') == '1\n'
    assert solve('1 4\n') == '2\n'
    assert solve('1 5\n') == '-1\n'
    assert solve('1 6\n') == '2\n'
    assert solve('3024 94058496\n') == '12\n'
    assert solve('1953125 500000000\n') == '8\n'
    assert solve('139999978 419999934\n') == '1\n'
    assert solve('1 223092870\n') == '-1\n'
    assert solve('2 5\n') == '-1\n'
    assert solve('289777775 341477104\n') == '-1\n'
    assert solve('12 26\n') == '-1\n'
    assert solve('4 9\n') == '-1\n'
    assert solve('5 11\n') == '-1\n'
    assert solve('3 83\n') == '-1\n'
    assert solve('40 123\n') == '-1\n'
    assert solve('3 10\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
