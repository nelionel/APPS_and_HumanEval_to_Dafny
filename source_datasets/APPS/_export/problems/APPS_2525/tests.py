import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('a\n4\n2 1 p\n1\n2 2 c\n1\n') == 'cpa\n'
    assert solve('a\n6\n2 2 a\n2 1 b\n1\n2 2 c\n1\n1\n') == 'aabc\n'
    assert solve('y\n1\n2 1 x\n') == 'xy\n'
    print('OK')

if __name__ == '__main__':
    main()
