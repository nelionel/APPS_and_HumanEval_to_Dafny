import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2\n1 3\n') == '0\n'
    assert solve('5\n1 2\n2 3\n3 4\n4 5\n') == '2\n'
    assert solve('10\n3 8\n6 2\n9 7\n10 1\n3 5\n1 3\n6 7\n5 4\n3 6\n') == '16\n'
    assert solve('10\n7 6\n2 7\n4 1\n8 5\n9 4\n5 3\n8 7\n10 8\n10 4\n') == '16\n'
    assert solve('10\n2 6\n3 7\n8 4\n4 10\n6 9\n9 7\n3 10\n1 2\n5 8\n') == '16\n'
    assert solve('10\n6 9\n9 7\n9 4\n10 9\n9 1\n9 8\n9 2\n9 5\n3 9\n') == '0\n'
    assert solve('2\n1 2\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
