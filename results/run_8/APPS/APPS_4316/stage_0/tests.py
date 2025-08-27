import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('ASSA\n') == 'Yes\n'
    assert solve('STOP\n') == 'No\n'
    assert solve('FFEE\n') == 'Yes\n'
    assert solve('FREE\n') == 'No\n'
    assert solve('AVVA\n') == 'Yes\n'
    assert solve('HHTT\n') == 'Yes\n'
    assert solve('ILIL\n') == 'Yes\n'
    assert solve('ZZZZ\n') == 'No\n'
    assert solve('OPQN\n') == 'No\n'
    assert solve('YSKY\n') == 'No\n'
    assert solve('JJKP\n') == 'No\n'
    assert solve('TGHH\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
