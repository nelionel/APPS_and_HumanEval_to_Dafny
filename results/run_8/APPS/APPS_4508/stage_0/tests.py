import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n1 2\n2 3\n2 4\n4 5\n4 6\n5 7\n') == '2\n'
    assert solve('7\n1 2\n1 3\n2 4\n2 5\n3 6\n1 7\n') == '0\n'
    assert solve('7\n1 2\n2 3\n3 4\n3 5\n3 6\n3 7\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
