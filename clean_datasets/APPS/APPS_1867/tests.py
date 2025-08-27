import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 1 2 2 1\n') == '1 5'
    assert solve('5\n1 2 2 3 1\n') == '2 3'
    assert solve('6\n1 2 2 1 1 2\n') == '1 5'
    assert solve('10\n1 1000000 2 1000000 3 2 1000000 1 2 1\n') == '2 7'
    assert solve('10\n1 2 3 4 5 5 1 2 3 4\n') == '5 6'
    assert solve('10\n1 1 2 1 1 2 2 1 2 3\n') == '1 8'
    assert solve('10\n5 4 3 2 1 1 2 3 4 5\n') == '5 6'
    assert solve('10\n1 10 100 1000 10000 1 10 100 1000 10000\n') == '1 6'
    assert solve('10\n9 9 9 9 8 9 8 8 8 8\n') == '1 6'
    assert solve('10\n1 11 111 1111 1 11 11 1 1111 1111\n') == '2 7'
    print('OK')

if __name__ == '__main__':
    main()
