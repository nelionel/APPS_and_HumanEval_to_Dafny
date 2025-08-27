import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n') == '2\n'
    assert solve('2\n1 5\n') == '4\n'
    assert solve('1\n1073741823\n') == '0\n'
    assert solve('2\n0 1073741823\n') == '536870912\n'
    assert solve('5\n1073741823 1073741823 1073741823 1073741823 1073741823\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
