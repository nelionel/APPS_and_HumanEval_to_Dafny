import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n24 30\n') == '7\n'
    assert solve('2\n6 8\n3 3\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
