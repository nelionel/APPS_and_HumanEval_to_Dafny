import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 1 2 1 2\n') == '2\n2\n3\n2\n3\n'
    assert solve('4\n1 2 3 4\n') == '0\n0\n0\n0\n'
    assert solve('5\n3 3 3 3 3\n') == '6\n6\n6\n6\n6\n'
    assert solve('8\n1 2 1 4 2 1 4 1\n') == '5\n7\n5\n7\n7\n5\n7\n5\n'
    print('OK')

if __name__ == '__main__':
    main()
