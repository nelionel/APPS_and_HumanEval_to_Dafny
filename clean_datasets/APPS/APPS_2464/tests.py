import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n2 1 1\n3 2 0\n4 2 1\n5 2 0\n6 7 1\n7 2 1\n') == '34\n'
    assert solve('2\n1 2 1\n') == '2\n'
    assert solve('2\n1 2 0\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
