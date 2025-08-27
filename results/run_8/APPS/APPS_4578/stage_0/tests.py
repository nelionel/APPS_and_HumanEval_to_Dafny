import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1000\n120\n100\n140\n') == '9\n'
    assert solve('4 360\n90\n90\n90\n90\n') == '4\n'
    assert solve('5 3000\n150\n130\n150\n130\n110\n') == '26\n'
    print('OK')

if __name__ == '__main__':
    main()
