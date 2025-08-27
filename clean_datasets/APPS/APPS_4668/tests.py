import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0 4 5\n1 7 6\n0 5 9\n1 7 2') == '8.19'
    assert solve('5 8.8 9\n4 -1 3\n7 8.7 3.3\n4.4 5.1 6.3') == '5.69'
    print('OK')

if __name__ == '__main__':
    main()
