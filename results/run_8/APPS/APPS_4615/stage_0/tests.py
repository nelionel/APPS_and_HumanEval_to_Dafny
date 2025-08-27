import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2 10 20 15 200\n') == '110 10\n'
    assert solve('1 2 1 2 100 1000\n') == '200 100\n'
    assert solve('17 19 22 26 55 2802\n') == '2634 934\n'
    print('OK')

if __name__ == '__main__':
    main()
