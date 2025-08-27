import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 10\n') == '10\n'
    assert solve('2 -4 4\n') == '5\n'
    assert solve('1 1 1\n') == '1\n'
    assert solve('1 0 0\n') == '1\n'
    assert solve('1 0 1\n') == '2\n'
    assert solve('1 10181 10182\n') == '2\n'
    assert solve('1 10182 10183\n') == '2\n'
    assert solve('1 -191 1011\n') == '1203\n'
    assert solve('2 0 0\n') == '1\n'
    assert solve('2 0 1\n') == '1\n'
    assert solve('2 1 2\n') == '1\n'
    assert solve('2 2 3\n') == '1\n'
    assert solve('2 -1 0\n') == '1\n'
    assert solve('2 -1 1\n') == '1\n'
    assert solve('2 -7 -6\n') == '1\n'
    assert solve('2 -7 -5\n') == '1\n'
    assert solve('2 -6 -6\n') == '1\n'
    assert solve('2 -6 -4\n') == '2\n'
    assert solve('2 -6 13\n') == '10\n'
    assert solve('2 -19171 1911\n') == '10541\n'
    print('OK')

if __name__ == '__main__':
    main()
