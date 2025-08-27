import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n2 1\n1 2\n3 4\n5 5\n5 5 6 6 5\n1 2 5 4 3\n5 3\n1 2 3 4 5\n10 9 10 10 9\n4 0\n2 2 4 3\n2 4 2 3\n4 4\n1 2 2 1\n4 4 5 4\n') == '6\n27\n39\n11\n17\n'
    assert solve('1\n6 1\n1 4 2 23 15 13\n5 6 4 1 15 24\n') == '81\n'
    print('OK')

if __name__ == '__main__':
    main()
