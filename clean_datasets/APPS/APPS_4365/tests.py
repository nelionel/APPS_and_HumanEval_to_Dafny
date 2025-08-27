import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '2\n'
    assert solve('6\n') == '9\n'
    assert solve('11\n') == '30\n'
    assert solve('50\n') == '625\n'
    assert solve('100\n') == '2500\n'
    assert solve('99\n') == '2450\n'
    assert solve('98\n') == '2401\n'
    assert solve('67\n') == '1122\n'
    assert solve('2\n') == '1\n'
    assert solve('44\n') == '484\n'
    print('OK')

if __name__ == '__main__':
    main()
