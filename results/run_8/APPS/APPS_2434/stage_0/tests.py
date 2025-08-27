import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n6 3\n7 3\n') == 'YES\nNO\n'
    assert solve('1\n69 68\n') == 'NO\n'
    assert solve('2\n69 68\n11 9\n') == 'NO\nNO\n'
    print('OK')

if __name__ == '__main__':
    main()
