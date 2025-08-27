import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 3\n') == '3\n'
    assert solve('0 1\n') == '0\n'
    assert solve('32 21\n') == '58\n'
    assert solve('100 100\n') == '200\n'
    assert solve('0 0\n') == '0\n'
    assert solve('1 0\n') == '1\n'
    assert solve('74 28\n') == '125\n'
    assert solve('39 85\n') == '101\n'
    assert solve('93 70\n') == '174\n'
    assert solve('98 96\n') == '195\n'
    assert solve('99 99\n') == '198\n'
    print('OK')

if __name__ == '__main__':
    main()
