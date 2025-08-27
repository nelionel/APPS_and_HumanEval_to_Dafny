import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n5 4 0\n1 5 4 3 2\n5 4 1\n1 5 4 3 2\n5 4 4\n10 20 30 40 50\n10 7 3\n4 6 8 2 9 9 7 4 10 9\n') == '15\n19\n150\n56\n'
    assert solve('2\n5 4 1\n1 5 4 3 2\n5 4 1\n1 5 4 3 2\n') == '19\n19\n'
    print('OK')

if __name__ == '__main__':
    main()
