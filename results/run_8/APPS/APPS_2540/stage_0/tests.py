import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2 3 4\n1 2\n2 3\n2 4\n') == '10 9 3 4\n'
    assert solve('15\n1 2 3 1 2 3 3 1 1 3 2 2 1 2 3\n1 2\n1 3\n1 4\n1 14\n1 15\n2 5\n2 6\n2 7\n3 8\n3 9\n3 10\n4 11\n4 12\n4 13\n') == '6 5 4 3 2 3 3 1 1 3 2 2 1 2 3\n'
    print('OK')

if __name__ == '__main__':
    main()
