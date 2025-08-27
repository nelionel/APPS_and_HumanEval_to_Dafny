import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\n9 4 1 7 10 1 6 5\n1 2\n2 3\n1 4\n1 5\n5 6\n5 7\n5 8\n') == '121\n'
    assert solve('1\n1337\n') == '0\n'
    assert solve('2\n12345 65432\n2 1\n') == '65432\n'
    print('OK')

if __name__ == '__main__':
    main()
