import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n0 0\n1 1\n0 3\n1 2') == '14\n'
    assert solve('4\n0 0\n0 2\n0 4\n2 0\n') == '6\n'
    assert solve('3\n-1 -1\n1 0\n3 1') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
