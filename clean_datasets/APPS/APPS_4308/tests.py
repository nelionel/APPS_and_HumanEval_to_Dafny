import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 3\n') == '1\n'
    assert solve('100 10\n') == '0\n'
    assert solve('1 1\n') == '0\n'
    assert solve('100 100\n') == '0\n'
    assert solve('99 33\n') == '0\n'
    assert solve('21 2\n') == '1\n'
    assert solve('100 1\n') == '0\n'
    assert solve('99 49\n') == '1\n'
    assert solve('78 25\n') == '1\n'
    assert solve('3 89\n') == '1\n'
    assert solve('91 7\n') == '0\n'
    assert solve('27 81\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
