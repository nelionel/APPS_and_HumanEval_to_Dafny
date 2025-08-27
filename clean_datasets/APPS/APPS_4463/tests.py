import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('yx\naxy\n') == 'Yes\n'
    assert solve('ratcode\natlas\n') == 'Yes\n'
    assert solve('cd\nabc\n') == 'No\n'
    assert solve('w\nww\n') == 'Yes\n'
    assert solve('zzz\nzzz\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
