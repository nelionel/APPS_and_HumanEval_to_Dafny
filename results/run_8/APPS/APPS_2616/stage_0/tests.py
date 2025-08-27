import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n3\n2 5 4\n8\n1 1 1 1 1 1 1 1\n6\n1 2 3 4 5 6\n6\n1 1 2 1 2 2\n1\n1000000000\n5\n1 2 2 1 1\n3\n1 1 1\n') == 'First\nSecond\nSecond\nFirst\nFirst\nSecond\nFirst\n'
    assert solve('1\n6\n1 1 2 2 1 1\n') == 'First\n'
    print('OK')

if __name__ == '__main__':
    main()
