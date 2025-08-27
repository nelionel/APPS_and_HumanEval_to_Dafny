import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n4\n1 3 1 3\n3\n3 3 2\n5\n2 3 3 4 2\n3\n1 1 2\n') == '2\n1\n2\n0\n'
    assert solve('1\n9\n3 3 3 3 3 3 3 3 4\n') == '2\n'
    assert solve('2\n3\n1 2 3\n6\n1 1 3 2 10000 1000\n') == '1\n4\n'
    assert solve('1\n6\n100 50 50 50 50 50\n') == '4\n'
    assert solve('1\n6\n1 1 3 2 10000 1000\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
