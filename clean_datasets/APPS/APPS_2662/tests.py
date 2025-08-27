import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2\n1\n4\n5\n3\n') == '2\n'
    assert solve('4\n0\n0\n0\n0\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
