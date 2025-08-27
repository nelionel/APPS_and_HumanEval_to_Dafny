import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('81 58\n') == '110\n'
    assert solve('4 54\n') == '31\n'
    assert solve('1 2\n') == '2\n'
    assert solve('100 100\n') == '150\n'
    assert solve('1 100\n') == '51\n'
    assert solve('100 2\n') == '101\n'
    assert solve('76 48\n') == '100\n'
    assert solve('66 24\n') == '78\n'
    assert solve('89 20\n') == '99\n'
    print('OK')

if __name__ == '__main__':
    main()
