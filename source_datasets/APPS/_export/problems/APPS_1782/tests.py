import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('11 3\n') == '3 1 2 1 1 2 3 2 2 3 1\n'
    assert solve('5 2\n') == '-1\n'
    assert solve('2 2\n') == '-1\n'
    assert solve('3 2\n') == '-1\n'
    assert solve('6 2\n') == '1 1 2 2 1 2\n'
    assert solve('999999 333334\n') == '-1\n'
    assert solve('9 3\n') == '3 1 1 2 1 3 2 2 3\n'
    assert solve('365561 143151\n') == '-1\n'
    assert solve('950059 419028\n') == '-1\n'
    assert solve('20354 8642\n') == '-1\n'
    assert solve('18 6\n') == '1 1 5 2 1 6 4 6 3 4 5 3 3 2 6 5 4 2\n'
    assert solve('10 2\n') == '1 1 2 1 1 2 2 1 2 2\n'
    print('OK')

if __name__ == '__main__':
    main()
