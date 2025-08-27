import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 3 4\n1 2\n2 3\n') == '1\n'
    assert solve('3\n2 3 4\n1 3\n2 3\n') == '2\n'
    assert solve('3\n1 1 1\n1 2\n2 3\n') == '0\n'
    assert solve('4\n4 9 19 20\n2 4\n2 3\n4 1\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
