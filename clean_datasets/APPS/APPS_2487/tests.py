import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 3\n2 3\n') == '7\n'
    assert solve('2\n1 2\n') == '3\n'
    assert solve('10\n5 3\n5 7\n8 9\n1 9\n9 10\n8 4\n7 4\n6 10\n7 2\n') == '113\n'
    print('OK')

if __name__ == '__main__':
    main()
