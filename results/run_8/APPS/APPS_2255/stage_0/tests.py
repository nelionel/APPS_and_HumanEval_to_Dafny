import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n1 2\n1 3\n') == '1 2 3 \n'
    assert solve('5 5\n1 4\n3 4\n5 4\n3 2\n1 5\n') == '1 4 3 2 5 \n'
    assert solve('10 10\n1 4\n6 8\n2 5\n3 7\n9 4\n5 6\n3 4\n8 10\n8 9\n1 10\n') == '1 4 3 7 9 8 6 5 2 10 \n'
    assert solve('1 1\n1 1\n') == '1 \n'
    assert solve('2 1\n1 2\n') == '1 2 \n'
    print('OK')

if __name__ == '__main__':
    main()
