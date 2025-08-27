import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n4\n2\n72\n10\n') == '2\n1\n61\n6\n'
    assert solve('1\n576460752303423487\n') == '576460751543338132\n'
    print('OK')

if __name__ == '__main__':
    main()
