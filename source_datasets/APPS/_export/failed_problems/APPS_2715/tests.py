import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('0\n') == '4\n3 3 3 3\n'
    assert solve('1\n') == '3\n1 0 3\n'
    assert solve('2\n') == '2\n2 2\n'
    assert solve('3\n') == '7\n27 0 0 0 0 0 0\n'
    assert solve('1234567894848\n') == '10\n1000 193 256 777 0 1 1192 1234567891011 48 425\n'
    print('OK')

if __name__ == '__main__':
    main()
