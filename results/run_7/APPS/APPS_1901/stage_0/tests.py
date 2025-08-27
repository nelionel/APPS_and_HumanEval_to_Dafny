import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\n2 5 3 4 8\n1 4\n4 5\n') == '10\n'
    assert solve('10 0\n1 2 3 4 5 6 7 8 9 10\n') == '55\n'
    assert solve('10 5\n1 6 2 7 3 8 4 9 5 10\n1 2\n3 4\n5 6\n7 8\n9 10\n') == '15\n'
    assert solve('1 0\n0\n') == '0\n'
    assert solve('1 0\n1000000000\n') == '1000000000\n'
    assert solve('2 0\n0 0\n') == '0\n'
    assert solve('2 0\n1000000000 0\n') == '1000000000\n'
    assert solve('2 0\n0 1000000000\n') == '1000000000\n'
    assert solve('2 0\n1000000000 1000000000\n') == '2000000000\n'
    assert solve('2 1\n0 0\n1 2\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
