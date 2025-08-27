import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9 6\n1 1 1 3 5 3 5 7\n3 1\n1 5\n3 4\n7 3\n1 8\n1 9\n') == '3\n6\n8\n-1\n9\n4\n'
    assert solve('2 1\n1\n1 1\n') == '1\n'
    assert solve('13 12\n1 1 1 1 1 1 1 1 1 1 1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n1 1\n') == '1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n'
    print('OK')

if __name__ == '__main__':
    main()
