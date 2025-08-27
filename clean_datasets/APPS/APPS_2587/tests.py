import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1\n3\n') == '8\n998\n'
    assert solve('1\n2\n') == '98\n'
    print('OK')

if __name__ == '__main__':
    main()
