import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n2 3\n5\n2 1 1\n2 2 1\n1 1 1\n2 1 2\n2 2 0\n') == '4\n3\n3\n2\n3\n'
    assert solve('2\n4 4\n9\n1 1 1\n1 2 1\n1 3 1\n2 1 2\n2 2 2\n2 3 2\n2 3 1\n2 2 1\n2 1 1\n') == '7\n6\n5\n4\n3\n2\n2\n3\n4\n'
    assert solve('3\n2 1 1\n4\n1 1 1\n1 1 2\n1 1 3\n1 1 0\n') == '3\n3\n3\n4\n'
    assert solve('3\n3 1 1\n6\n1 1 1\n1 2 1\n1 2 2\n1 1 2\n1 1 3\n1 2 3\n') == '4\n3\n3\n4\n3\n4\n'
    assert solve('1\n30\n1\n1 26 1\n') == '29\n'
    print('OK')

if __name__ == '__main__':
    main()
