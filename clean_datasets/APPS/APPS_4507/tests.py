import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 4 5\n2 5 4 2 6 3 1\n2 1\n6 5\n2 1\n3 1\n') == '7\n'
    assert solve('9 4 8\n6 8 5 1 8 1 1 2 1\n9 2\n8 4\n5 3\n9 7\n') == '17\n'
    assert solve('5 1 4\n2 5 7 4 6\n5 4\n') == '17\n'
    print('OK')

if __name__ == '__main__':
    main()
