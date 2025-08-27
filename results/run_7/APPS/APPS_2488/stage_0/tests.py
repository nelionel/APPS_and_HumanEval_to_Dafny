import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 2\n1 2\n5 4\n9 2\n') == '2\n'
    assert solve('9 4 1\n1 5\n2 4\n3 3\n4 2\n5 1\n6 2\n7 3\n8 4\n9 5\n') == '5\n'
    assert solve('3 0 1\n300000000 1000000000\n100000000 1000000000\n200000000 1000000000\n') == '3000000000\n'
    print('OK')

if __name__ == '__main__':
    main()
