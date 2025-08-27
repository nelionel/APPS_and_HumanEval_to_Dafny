import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n') == '4\n'
    assert solve('4 8\n') == '6\n'
    assert solve('1 1\n') == '1\n'
    assert solve('10 10000\n') == '55\n'
    assert solve('1 10000\n') == '1\n'
    assert solve('10 1\n') == '1\n'
    assert solve('1 0\n') == '0\n'
    assert solve('10 0\n') == '0\n'
    assert solve('10 1022\n') == '53\n'
    assert solve('10 1023\n') == '55\n'
    assert solve('10 1024\n') == '55\n'
    assert solve('1 2\n') == '1\n'
    assert solve('1 200\n') == '1\n'
    assert solve('7 128\n') == '28\n'
    assert solve('8 198\n') == '34\n'
    assert solve('2 2\n') == '1\n'
    assert solve('2 3\n') == '3\n'
    assert solve('2 4\n') == '3\n'
    assert solve('2 100\n') == '3\n'
    assert solve('2 10000\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
