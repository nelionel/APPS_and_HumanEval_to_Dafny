import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n') == '7\n'
    assert solve('6 3\n') == '8\n'
    assert solve('1000 1000\n') == '1001\n'
    assert solve('123 5\n') == '153\n'
    assert solve('1000 2\n') == '1999\n'
    assert solve('1 2\n') == '1\n'
    assert solve('1 3\n') == '1\n'
    assert solve('1 4\n') == '1\n'
    assert solve('2 2\n') == '3\n'
    assert solve('3 2\n') == '5\n'
    assert solve('3 3\n') == '4\n'
    assert solve('999 2\n') == '1997\n'
    assert solve('1000 3\n') == '1499\n'
    assert solve('1000 4\n') == '1333\n'
    assert solve('1 1000\n') == '1\n'
    assert solve('80 970\n') == '80\n'
    assert solve('80 970\n') == '80\n'
    assert solve('80 970\n') == '80\n'
    assert solve('80 970\n') == '80\n'
    assert solve('80 970\n') == '80\n'
    print('OK')

if __name__ == '__main__':
    main()
