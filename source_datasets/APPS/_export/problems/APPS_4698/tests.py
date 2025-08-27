import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 1 4\n2\n1 1\n2 3\n') == '6\n9\n'
    assert solve('5\n7 2 3 8 5\n3\n4 2\n1 7\n4 13\n') == '19\n25\n30\n'
    print('OK')

if __name__ == '__main__':
    main()
