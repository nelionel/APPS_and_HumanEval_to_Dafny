import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 1 10\n') == '10\n'
    assert solve('1 2 5\n') == '2\n'
    assert solve('2 3 9\n') == '1\n'
    assert solve('4 8 9\n') == '1\n'
    assert solve('7 9 2\n') == '0\n'
    assert solve('10000 10000 10000\n') == '1\n'
    assert solve('24 22 9235\n') == '34\n'
    assert solve('74 8 417\n') == '1\n'
    assert solve('972 1 203\n') == '0\n'
    assert solve('550 1 754\n') == '1\n'
    assert solve('860 1 884\n') == '1\n'
    assert solve('358 2 809\n') == '2\n'
    assert solve('33 27 216\n') == '0\n'
    assert solve('2940 1 9311\n') == '3\n'
    assert solve('4624 1 1953\n') == '0\n'
    assert solve('2696 2 7345\n') == '2\n'
    assert solve('3443 2 6701\n') == '0\n'
    assert solve('3 613 2275\n') == '1\n'
    assert solve('1 10000 10000\n') == '1\n'
    assert solve('10000 1 10000\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
