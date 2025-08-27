import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2002\n2017\n') == '2032\n'
    assert solve('4500\n0\n') == '-4500\n'
    print('OK')

if __name__ == '__main__':
    main()
