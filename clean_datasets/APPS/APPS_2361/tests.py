import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n8 3 2\n4 2 4\n9 6 3\n42 0 7\n') == '3\n0\n1\n0\n'
    assert solve('1\n48 20 4\n') == '9\n'
    assert solve('1\n49 7 7\n') == '7\n'
    assert solve('1\n50 50 50\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
