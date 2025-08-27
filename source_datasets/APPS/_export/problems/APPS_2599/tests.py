import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n1 0\n1 1\n42 7\n13 7\n99 1\n99 0\n99 2\n') == '1\n0\n4\n-1\n599998\n99999999999\n7997\n'
    assert solve('2\n13 9\n17 9\n') == '-1\n-1\n'
    print('OK')

if __name__ == '__main__':
    main()
