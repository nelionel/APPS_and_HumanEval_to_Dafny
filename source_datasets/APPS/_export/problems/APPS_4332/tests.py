import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('12\n') == 'Yes\n'
    assert solve('101\n') == 'No\n'
    assert solve('999999999\n') == 'Yes\n'
    assert solve('1000000000\n') == 'Yes\n'
    assert solve('693828976\n') == 'No\n'
    assert solve('873041724\n') == 'Yes\n'
    assert solve('689670774\n') == 'Yes\n'
    assert solve('972655544\n') == 'No\n'
    assert solve('506479109\n') == 'Yes\n'
    assert solve('851001073\n') == 'No\n'
    assert solve('819077367\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
