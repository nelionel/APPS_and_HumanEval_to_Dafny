import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n3 2 2 4 1\n1 2 2 2 1\n') == '14\n'
    assert solve('4\n1 1 1 1\n1 1 1 1\n') == '5\n'
    assert solve('7\n3 3 4 5 4 5 3\n5 3 4 4 2 3 2\n') == '29\n'
    assert solve('1\n2\n3\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
