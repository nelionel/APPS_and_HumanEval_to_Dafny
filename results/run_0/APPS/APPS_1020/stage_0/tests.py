import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3 1\n') == '8\n'
    assert solve('7 9 1\n') == '28\n'
    assert solve('7 9 2\n') == '40\n'
    assert solve('18 26 3\n') == '204\n'
    assert solve('63 34 8\n') == '1072\n'
    assert solve('100 100 25\n') == '5100\n'
    assert solve('4 3 1\n') == '10\n'
    assert solve('3 4 1\n') == '10\n'
    assert solve('3 10 1\n') == '22\n'
    assert solve('12 3 1\n') == '26\n'
    assert solve('4 4 1\n') == '12\n'
    assert solve('10 4 1\n') == '24\n'
    assert solve('4 12 1\n') == '28\n'
    assert solve('10 10 1\n') == '36\n'
    assert solve('10 10 2\n') == '56\n'
    assert solve('12 10 1\n') == '40\n'
    assert solve('10 12 2\n') == '64\n'
    assert solve('12 11 1\n') == '42\n'
    assert solve('11 12 2\n') == '68\n'
    assert solve('12 11 3\n') == '78\n'
    print('OK')

if __name__ == '__main__':
    main()
