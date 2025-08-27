import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2 4\n3 4 2 3 1\n3 2 3 4 1\n') == 'TRUTH\n'
    assert solve('3 1 2\n1 2 3\n3 1 2\n') == 'LIE\n'
    assert solve('4 2 4\n1 1 1 1\n1 1 1 1\n') == 'TRUTH\n'
    assert solve('5 1 3\n2 2 2 1 2\n2 2 2 1 2\n') == 'TRUTH\n'
    assert solve('7 1 4\n2 5 5 5 4 3 4\n2 5 5 5 4 3 4\n') == 'TRUTH\n'
    assert solve('10 1 10\n6 7 6 1 10 10 9 5 3 9\n7 10 9 6 1 5 9 3 10 6\n') == 'TRUTH\n'
    assert solve('1 1 1\n1\n1\n') == 'TRUTH\n'
    assert solve('4 3 4\n1 2 3 4\n2 1 3 4\n') == 'LIE\n'
    assert solve('7 2 4\n1 2 3 4 5 7 6\n1 2 3 4 5 6 7\n') == 'LIE\n'
    assert solve('5 1 2\n1 2 3 4 5\n1 2 3 5 4\n') == 'LIE\n'
    assert solve('8 3 6\n5 3 1 1 1 1 3 5\n3 3 1 1 1 1 5 5\n') == 'LIE\n'
    assert solve('4 2 2\n2 1 2 2\n1 2 2 2\n') == 'LIE\n'
    print('OK')

if __name__ == '__main__':
    main()
