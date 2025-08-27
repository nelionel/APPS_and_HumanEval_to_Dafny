import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('16\n') == 'pon\n'
    assert solve('2\n') == 'hon\n'
    assert solve('183\n') == 'bon\n'
    assert solve('999\n') == 'hon\n'
    assert solve('1\n') == 'pon\n'
    assert solve('440\n') == 'pon\n'
    assert solve('73\n') == 'bon\n'
    assert solve('24\n') == 'hon\n'
    assert solve('438\n') == 'pon\n'
    assert solve('575\n') == 'hon\n'
    assert solve('7\n') == 'hon\n'
    assert solve('3\n') == 'bon\n'
    print('OK')

if __name__ == '__main__':
    main()
