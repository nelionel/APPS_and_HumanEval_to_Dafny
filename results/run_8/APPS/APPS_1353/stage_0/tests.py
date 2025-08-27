import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2 1 2\n') == '6\n'
    assert solve('5 2 2 3\n') == '8\n'
    assert solve('10 3 5 1\n') == '4\n'
    assert solve('1000 1 1000 1000\n') == '1000000\n'
    assert solve('1000 3 1000 1000\n') == '334000\n'
    assert solve('1 1 1 1\n') == '1\n'
    assert solve('10 2 1 1\n') == '5\n'
    assert solve('1 1000 1 2\n') == '1\n'
    assert solve('1 1000 3 2\n') == '2\n'
    assert solve('10 3 1 2\n') == '7\n'
    assert solve('995 1 2 1\n') == '995\n'
    assert solve('556 2 16 15\n') == '4170\n'
    assert solve('477 2 16 14\n') == '3346\n'
    assert solve('101 110 1 100\n') == '100\n'
    assert solve('9 3 3 10\n') == '27\n'
    assert solve('100 8 10 1\n') == '13\n'
    assert solve('6 4 1 3\n') == '5\n'
    assert solve('8 5 2 8\n') == '14\n'
    assert solve('1000 2 1 1000\n') == '1000\n'
    print('OK')

if __name__ == '__main__':
    main()
