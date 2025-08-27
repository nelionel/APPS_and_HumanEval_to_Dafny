import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n7 3\n1 5\n22 5\n987 13\n') == '3\n1\n5\n77\n'
    assert solve('7\n7 3\n1 5\n22 5\n987 13\n7 3\n1 5\n22 5\n') == '3\n1\n5\n77\n3\n1\n5\n'
    print('OK')

if __name__ == '__main__':
    main()
