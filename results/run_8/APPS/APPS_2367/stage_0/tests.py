import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3 1 1\n') == '2\n'
    assert solve('10 7 3 4\n') == '3570\n'
    assert solve('100000 100000 99999 99999\n') == '1\n'
    assert solve('100000 100000 44444 55555\n') == '738162020\n'
    print('OK')

if __name__ == '__main__':
    main()
