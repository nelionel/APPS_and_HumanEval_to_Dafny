import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('999\n') == 'ABC\n'
    assert solve('1000\n') == 'ABD\n'
    assert solve('1481\n') == 'ABD\n'
    assert solve('1\n') == 'ABC\n'
    assert solve('1998\n') == 'ABD\n'
    assert solve('91\n') == 'ABC\n'
    assert solve('514\n') == 'ABC\n'
    assert solve('1513\n') == 'ABD\n'
    assert solve('1285\n') == 'ABD\n'
    print('OK')

if __name__ == '__main__':
    main()
