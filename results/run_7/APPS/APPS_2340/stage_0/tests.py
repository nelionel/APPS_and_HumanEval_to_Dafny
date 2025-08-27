import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n3 2\n3 1\n8 6\n8 7 6 5 3 2\n9 6\n9 8 5 4 3 1\n1 1\n1\n') == '0\n1\n2\n0\n'
    assert solve('28\n8 4\n8 7 6 3\n8 5\n8 7 6 3 1\n8 5\n8 7 6 3 2\n8 6\n8 7 6 3 2 1\n8 4\n8 7 6 4\n8 5\n8 7 6 4 1\n8 5\n8 7 6 4 2\n8 6\n8 7 6 4 2 1\n8 5\n8 7 6 4 3\n8 6\n8 7 6 4 3 1\n8 6\n8 7 6 4 3 2\n8 7\n8 7 6 4 3 2 1\n8 4\n8 7 6 5\n8 5\n8 7 6 5 1\n8 5\n8 7 6 5 2\n8 6\n8 7 6 5 2 1\n8 5\n8 7 6 5 3\n8 6\n8 7 6 5 3 1\n8 6\n8 7 6 5 3 2\n8 7\n8 7 6 5 3 2 1\n8 5\n8 7 6 5 4\n8 6\n8 7 6 5 4 1\n8 6\n8 7 6 5 4 2\n8 7\n8 7 6 5 4 2 1\n8 6\n8 7 6 5 4 3\n8 7\n8 7 6 5 4 3 1\n8 7\n8 7 6 5 4 3 2\n8 8\n8 7 6 5 4 3 2 1\n') == '1\n1\n0\n0\n1\n1\n2\n1\n0\n0\n1\n0\n1\n1\n2\n1\n2\n2\n1\n1\n0\n0\n1\n0\n1\n1\n0\n0\n'
    assert solve('4\n1 1\n1\n3 2\n3 1\n8 6\n8 7 6 5 3 2\n9 6\n9 8 5 4 3 1\n') == '0\n0\n1\n2\n'
    assert solve('1\n3 2\n3 2\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
