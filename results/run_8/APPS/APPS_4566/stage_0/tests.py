import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n1 2\n2 3\n1 4\n') == '2\n2\n1\n1\n'
    assert solve('2 5\n1 2\n2 1\n1 2\n2 1\n1 2\n') == '5\n5\n'
    assert solve('8 8\n1 2\n3 4\n1 5\n2 8\n3 7\n5 2\n4 1\n6 8\n') == '3\n3\n2\n2\n2\n1\n1\n2\n'
    print('OK')

if __name__ == '__main__':
    main()
