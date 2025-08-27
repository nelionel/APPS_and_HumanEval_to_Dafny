import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n1000000000\n') == '999999993\n'
    assert solve('2\n5 8\n') == '124\n'
    assert solve('5\n52 67 72 25 79\n') == '269312\n'
    print('OK')

if __name__ == '__main__':
    main()
