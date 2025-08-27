import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 1 2\n') == '6\n'
    assert solve('123 42 24\n') == '824071958\n'
    assert solve('1 1 0\n') == '1\n'
    assert solve('1000 501 501\n') == '646597996\n'
    assert solve('1000 999 799\n') == '0\n'
    assert solve('2 1 1\n') == '1\n'
    assert solve('2 2 0\n') == '0\n'
    assert solve('3 1 2\n') == '0\n'
    assert solve('3 2 2\n') == '1\n'
    assert solve('3 3 1\n') == '0\n'
    assert solve('4 2 0\n') == '2\n'
    assert solve('4 3 2\n') == '2\n'
    assert solve('4 4 3\n') == '6\n'
    assert solve('7 1 1\n') == '720\n'
    assert solve('7 7 6\n') == '720\n'
    assert solve('7 2 4\n') == '120\n'
    assert solve('7 4 4\n') == '216\n'
    assert solve('8 4 1\n') == '1440\n'
    assert solve('8 1 5\n') == '0\n'
    assert solve('8 8 7\n') == '5040\n'
    print('OK')

if __name__ == '__main__':
    main()
