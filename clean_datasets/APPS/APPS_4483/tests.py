import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1234\n150\n100\n') == '84\n'
    assert solve('1000\n108\n108\n') == '28\n'
    assert solve('579\n123\n456\n') == '0\n'
    assert solve('7477\n549\n593\n') == '405\n'
    print('OK')

if __name__ == '__main__':
    main()
