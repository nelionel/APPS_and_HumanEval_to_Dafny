import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('117\n') == 'Yes\n'
    assert solve('123\n') == 'No\n'
    assert solve('777\n') == 'Yes\n'
    assert solve('100\n') == 'No\n'
    assert solve('999\n') == 'No\n'
    assert solve('521\n') == 'No\n'
    assert solve('974\n') == 'Yes\n'
    assert solve('477\n') == 'Yes\n'
    assert solve('758\n') == 'Yes\n'
    assert solve('767\n') == 'Yes\n'
    assert solve('779\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
