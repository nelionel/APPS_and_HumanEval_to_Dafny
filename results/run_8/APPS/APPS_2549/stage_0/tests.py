import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n1 3 1\n2 1\n1 2\n') == '665496237\n1\n'
    assert solve('3 3\n4 2 6\n3 1\n1 2\n2 3\n') == '0\n8\n665496236\n'
    print('OK')

if __name__ == '__main__':
    main()
