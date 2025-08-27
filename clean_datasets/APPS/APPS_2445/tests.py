import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n3\n4\n') == '2\n3\n'
    assert solve('1\n10000001\n') == '5000001\n'
    assert solve('1\n69\n') == '35\n'
    print('OK')

if __name__ == '__main__':
    main()
