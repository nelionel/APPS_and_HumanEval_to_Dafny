import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n4\n') == '5\n'
    assert solve('19\n100\n') == '261\n'
    assert solve('10\n0\n') == '100\n'
    print('OK')

if __name__ == '__main__':
    main()
