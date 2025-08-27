import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 4\n7 1 1\n2 1 1\n4 0 1\n8 1 1\n1 0 1\n1 1 1\n1 0 1\n3 0 0\n') == '18\n'
    assert solve('5 2\n6 0 0\n9 0 0\n1 0 1\n2 1 1\n5 1 0\n') == '8\n'
    assert solve('5 3\n3 0 0\n2 1 0\n3 1 0\n5 0 1\n3 0 1\n') == '-1\n'
    assert solve('3 1\n3 0 1\n3 1 0\n3 0 0\n') == '6\n'
    assert solve('2 1\n7 1 1\n2 1 1\n') == '2\n'
    assert solve('5 1\n2 1 0\n2 0 1\n1 0 1\n1 1 0\n1 0 1\n') == '2\n'
    assert solve('6 3\n7 1 1\n8 0 0\n9 1 1\n6 1 0\n10 1 1\n5 0 0\n') == '26\n'
    print('OK')

if __name__ == '__main__':
    main()
