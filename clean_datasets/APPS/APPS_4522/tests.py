import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 5\n1 2 1\n3 2 3\n2 4 1\n4 5 2\n5 7 4\n3 6 2\n5 2 3 4 1\n') == '21 7 15 21 3 \n'
    assert solve('1 2\n1 2\n') == '0 0 \n'
    assert solve('3 3\n1 2 1\n2 3 2\n1 3 2\n') == '1 3 3 \n'
    print('OK')

if __name__ == '__main__':
    main()
