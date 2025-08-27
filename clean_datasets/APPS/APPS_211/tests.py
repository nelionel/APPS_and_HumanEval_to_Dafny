import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3 2\n') == '3\n'
    assert solve('5 4 2\n') == '6\n'
    assert solve('300 300 3\n') == '17717644\n'
    assert solve('300 282 7\n') == '234881124\n'
    assert solve('1000000000 1000000000 1000000000\n') == '999999991\n'
    assert solve('1000000000 800000000 2\n') == '785468433\n'
    assert solve('2 0 2\n') == '0\n'
    assert solve('2 1 2\n') == '1\n'
    assert solve('2 2 2\n') == '4\n'
    assert solve('3 2 2\n') == '2\n'
    assert solve('3 3 2\n') == '5\n'
    assert solve('10 7 3\n') == '7\n'
    assert solve('10 8 3\n') == '11\n'
    assert solve('10 8 5\n') == '8\n'
    assert solve('10 9 5\n') == '14\n'
    assert solve('972 100 2\n') == '100\n'
    assert solve('972 600 2\n') == '857317034\n'
    assert solve('972 900 2\n') == '129834751\n'
    assert solve('972 900 4\n') == '473803848\n'
    assert solve('972 900 5\n') == '682661588\n'
    print('OK')

if __name__ == '__main__':
    main()
