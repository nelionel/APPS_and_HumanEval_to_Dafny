import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 3\n1 1\n3 2\n') == '10\n'
    assert solve('4\n1 1\n1 1\n1 5\n1 100\n') == '101\n'
    assert solve('5\n3 10\n48 17\n31 199\n231 23\n3 2\n') == '6930\n'
    print('OK')

if __name__ == '__main__':
    main()
