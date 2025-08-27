import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n4\n1 4\n2 3\n3 6\n5 7\n3\n5 5\n5 5\n5 5\n6\n3 3\n1 1\n5 5\n1 5\n2 2\n4 4\n') == '2\n1\n5\n'
    assert solve('4\n2\n-1000000000 1000000000\n-1000000000 1000000000\n2\n-1000000000 0\n0 1000000000\n2\n-1000000000 -1\n1 1000000000\n2\n-1000000000 1\n-1 1000000000\n') == '1\n1\n1\n1\n'
    print('OK')

if __name__ == '__main__':
    main()
