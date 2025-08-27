import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2\n3 2 1 6 5 4\n') == '1\n'
    assert solve('10 5\n1 3 5 7 9 9 4 1 8 5\n') == '3\n'
    assert solve('20 4\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '1\n'
    assert solve('10 10\n8 4 5 7 6 9 2 2 3 5\n') == '7\n'
    assert solve('50 10\n1 2 3 4 5 6 7 8 9 10 10 1 1 1 1 1 1 1 1 1 10 1 1 1 1 1 1 1 1 1 10 1 1 1 1 1 1 1 1 1 10 1 1 1 1 1 1 1 1 1\n') == '2\n'
    assert solve('1 1\n1\n') == '1\n'
    assert solve('2 1\n1 1\n') == '1\n'
    assert solve('4 2\n2 1 1 3\n') == '1\n'
    assert solve('15 5\n5 5 5 5 5 1 2 3 4 5 1 2 3 4 5\n') == '1\n'
    assert solve('20 10\n3 3 3 3 3 3 3 3 2 3 3 3 3 3 3 3 3 3 6 4\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
