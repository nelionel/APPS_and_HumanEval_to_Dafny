import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 2\n1 2 3 2 1 3 2\n') == '2\n2 1 \n'
    assert solve('10 4\n2 3 3 1 1 2 1 2 3 3\n') == '3\n1 3 2 \n'
    assert solve('3 4\n1 1 2\n') == '2\n2 1 \n'
    assert solve('9 2\n1 2 3 4 5 6 7 8 9\n') == '2\n9 8 \n'
    assert solve('1 4\n1\n') == '1\n1 \n'
    assert solve('1 5\n1\n') == '1\n1 \n'
    assert solve('1 1\n5\n') == '1\n5 \n'
    print('OK')

if __name__ == '__main__':
    main()
