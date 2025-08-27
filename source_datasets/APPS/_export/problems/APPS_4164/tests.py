import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '4\n'
    assert solve('100\n') == '10000\n'
    assert solve('30\n') == '900\n'
    assert solve('27\n') == '729\n'
    assert solve('87\n') == '7569\n'
    assert solve('22\n') == '484\n'
    assert solve('8\n') == '64\n'
    assert solve('76\n') == '5776\n'
    assert solve('91\n') == '8281\n'
    assert solve('88\n') == '7744\n'
    assert solve('79\n') == '6241\n'
    assert solve('83\n') == '6889\n'
    assert solve('10\n') == '100\n'
    assert solve('52\n') == '2704\n'
    assert solve('60\n') == '3600\n'
    assert solve('80\n') == '6400\n'
    assert solve('94\n') == '8836\n'
    assert solve('1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
