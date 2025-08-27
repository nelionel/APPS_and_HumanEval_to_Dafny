import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 8\n') == 'Yes\n'
    assert solve('2 100\n') == 'No\n'
    assert solve('1 2\n') == 'Yes\n'
    assert solve('1 3\n') == 'No\n'
    assert solve('1 4\n') == 'Yes\n'
    assert solve('1 99\n') == 'No\n'
    assert solve('24 98\n') == 'No\n'
    assert solve('25 100\n') == 'Yes\n'
    assert solve('25 98\n') == 'Yes\n'
    assert solve('50 98\n') == 'No\n'
    assert solve('50 100\n') == 'Yes\n'
    assert solve('51 100\n') == 'No\n'
    assert solve('32 96\n') == 'Yes\n'
    assert solve('32 97\n') == 'No\n'
    assert solve('100 1\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
