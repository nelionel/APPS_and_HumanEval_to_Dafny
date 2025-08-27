import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n2 1 3\n') == '2 0 1 \n'
    assert solve('5\n3 1 4 2 5\n4 5 1 3 2\n') == '3 2 0 0 0 \n'
    assert solve('6\n6 5 4 3 2 1\n6 5 3 4 2 1\n') == '1 1 2 0 1 1 \n'
    assert solve('1\n1\n1\n') == '1 \n'
    assert solve('7\n7 6 3 1 5 4 2\n2 3 1 6 4 7 5\n') == '7 0 0 0 0 0 0 \n'
    assert solve('10\n4 7 10 2 1 8 3 5 9 6\n4 2 7 1 8 10 5 3 9 6\n') == '1 3 0 1 1 0 2 0 1 1 \n'
    print('OK')

if __name__ == '__main__':
    main()
