import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 3\n0\n1\n2\n2\n0\n0\n10\n') == '1\n2\n3\n3\n4\n4\n7\n'
    assert solve('4 3\n1\n2\n1\n2\n') == '0\n0\n0\n0\n'
    print('OK')

if __name__ == '__main__':
    main()
