import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('13\n1 1 1 2 2 2 3 3 3 4 4 4 5\n') == '13'
    assert solve('5\n10 2 5 4 1\n') == '5'
    assert solve('1\n10\n') == '1'
    assert solve('7\n3 2 1 1 4 5 1\n') == '6'
    assert solve('6\n1 1 1 2 2 2\n') == '5'
    assert solve('10\n8 8 1 1 1 2 7 7 8 4\n') == '5'
    assert solve('10\n4 10 4 4 5 10 10 4 10 10\n') == '9'
    assert solve('10\n8 8 8 8 8 8 8 8 8 8\n') == '10'
    assert solve('10\n9 2 9 10 10 10 2 5 6 6\n') == '7'
    print('OK')

if __name__ == '__main__':
    main()
