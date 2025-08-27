import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0\n1\n1\n0\n') == '0\n'
    assert solve('0\n0\n0\n0\n') == '0\n'
    assert solve('1\n0\n0\n0\n') == '1\n'
    assert solve('0\n1\n0\n0\n') == '0\n'
    assert solve('1\n1\n0\n0\n') == '1\n'
    assert solve('0\n0\n1\n0\n') == '0\n'
    assert solve('1\n0\n1\n0\n') == '0\n'
    assert solve('1\n1\n1\n0\n') == '1\n'
    assert solve('0\n0\n0\n1\n') == '1\n'
    assert solve('1\n0\n0\n1\n') == '1\n'
    assert solve('0\n1\n0\n1\n') == '0\n'
    assert solve('1\n1\n0\n1\n') == '0\n'
    assert solve('0\n0\n1\n1\n') == '1\n'
    assert solve('1\n0\n1\n1\n') == '1\n'
    assert solve('0\n1\n1\n1\n') == '0\n'
    assert solve('1\n1\n1\n1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
