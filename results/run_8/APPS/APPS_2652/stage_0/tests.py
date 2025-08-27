import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 5\n3 9\n7 8\n') == '3\n'
    assert solve('6\n8 3\n4 9\n12 19\n18 1\n13 5\n7 6\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
