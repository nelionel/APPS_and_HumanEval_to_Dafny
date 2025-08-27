import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('30 100\n') == '100\n'
    assert solve('12 100\n') == '50\n'
    assert solve('0 100\n') == '0\n'
    assert solve('100 2\n') == '2\n'
    assert solve('5 1000\n') == '0\n'
    assert solve('6 482\n') == '241\n'
    assert solve('13 298\n') == '298\n'
    assert solve('60 654\n') == '654\n'
    print('OK')

if __name__ == '__main__':
    main()
