import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 1\n') == '1\n'
    assert solve('4 2\n') == '7\n'
    assert solve('5 3\n') == '31\n'
    assert solve('5 4\n') == '76\n'
    assert solve('200 1\n') == '1\n'
    assert solve('200 2\n') == '19901\n'
    assert solve('200 3\n') == '2646701\n'
    assert solve('200 4\n') == '584811251\n'
    assert solve('400 1\n') == '1\n'
    assert solve('400 2\n') == '79801\n'
    assert solve('400 3\n') == '21253401\n'
    assert solve('400 4\n') == '9477912501\n'
    assert solve('600 1\n') == '1\n'
    assert solve('600 2\n') == '179701\n'
    assert solve('600 3\n') == '71820101\n'
    assert solve('600 4\n') == '48187303751\n'
    assert solve('800 1\n') == '1\n'
    assert solve('800 2\n') == '319601\n'
    assert solve('800 3\n') == '170346801\n'
    assert solve('800 4\n') == '152620985001\n'
    print('OK')

if __name__ == '__main__':
    main()
