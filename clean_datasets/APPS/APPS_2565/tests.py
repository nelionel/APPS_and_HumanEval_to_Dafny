import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 3 2\n3 3 1\n4 0 1\n2 3 0\n0 0 1\n0 0 1\n') == '4\n2\n0\n'
    assert solve('1\n45094381 58629867 47778466\n33028864 48902149 69571701\n') == '46602292\n'
    print('OK')

if __name__ == '__main__':
    main()
