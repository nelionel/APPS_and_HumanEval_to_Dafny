import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('25\n') == 'No\n'
    assert solve('30\n') == 'Yes\n'
    assert solve('40\n') == 'Yes\n'
    assert solve('-40\n') == 'No\n'
    assert solve('29\n') == 'No\n'
    assert solve('-29\n') == 'No\n'
    assert solve('-30\n') == 'No\n'
    assert solve('31\n') == 'Yes\n'
    assert solve('-36\n') == 'No\n'
    assert solve('32\n') == 'Yes\n'
    assert solve('4\n') == 'No\n'
    assert solve('32\n') == 'Yes\n'
    assert solve('-20\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
