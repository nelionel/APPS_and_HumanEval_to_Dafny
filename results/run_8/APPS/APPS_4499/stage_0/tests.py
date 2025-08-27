import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('atcoder beginner contest\n') == 'ABC\n'
    assert solve('resident register number\n') == 'RRN\n'
    assert solve('k nearest neighbor\n') == 'KNN\n'
    assert solve('async layered coding\n') == 'ALC\n'
    print('OK')

if __name__ == '__main__':
    main()
