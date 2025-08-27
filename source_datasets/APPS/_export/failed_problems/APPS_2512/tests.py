import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2 3\n1 1 3\n2 1 4\n1 2 5\n') == '8\n'
    assert solve('2 5 5\n1 1 3\n2 4 20\n1 2 1\n1 3 4\n1 4 2\n') == '29\n'
    assert solve('4 5 10\n2 5 12\n1 5 12\n2 3 15\n1 2 20\n1 1 28\n2 4 26\n3 2 27\n4 5 21\n3 5 10\n1 3 10\n') == '142\n'
    print('OK')

if __name__ == '__main__':
    main()
