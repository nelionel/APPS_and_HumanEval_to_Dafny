import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1 8 7 2 4\n9 7 2 9 3\n') == '646\n'
    assert solve('1\n1000000\n1000000\n') == '757402647\n'
    assert solve('2\n1 3\n4 2\n') == '20\n'
    print('OK')

if __name__ == '__main__':
    main()
