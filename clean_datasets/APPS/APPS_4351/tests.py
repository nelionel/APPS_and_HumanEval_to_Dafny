import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('575\n') == 'Yes\n'
    assert solve('123\n') == 'No\n'
    assert solve('812\n') == 'No\n'
    assert solve('100\n') == 'No\n'
    assert solve('999\n') == 'Yes\n'
    assert solve('171\n') == 'Yes\n'
    assert solve('521\n') == 'No\n'
    assert solve('974\n') == 'No\n'
    assert solve('225\n') == 'No\n'
    assert solve('844\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
