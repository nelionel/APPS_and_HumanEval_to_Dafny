import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('B\n') == 'A\n'
    assert solve('a\n') == 'a\n'
    assert solve('A\n') == 'A\n'
    assert solve('G\n') == 'A\n'
    assert solve('Y\n') == 'A\n'
    assert solve('Z\n') == 'A\n'
    assert solve('b\n') == 'a\n'
    assert solve('r\n') == 'a\n'
    assert solve('x\n') == 'a\n'
    assert solve('z\n') == 'a\n'
    print('OK')

if __name__ == '__main__':
    main()
