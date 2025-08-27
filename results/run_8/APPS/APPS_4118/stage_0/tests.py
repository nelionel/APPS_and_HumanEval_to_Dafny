import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 5\n') == '10\n'
    assert solve('5 10\n') == '-1\n'
    assert solve('9 9\n') == '81\n'
    assert solve('1 1\n') == '1\n'
    assert solve('3 1\n') == '3\n'
    assert solve('2 2\n') == '4\n'
    assert solve('2 4\n') == '8\n'
    assert solve('3 3\n') == '9\n'
    assert solve('1 11\n') == '-1\n'
    assert solve('3 4\n') == '12\n'
    assert solve('3 5\n') == '15\n'
    assert solve('2 8\n') == '16\n'
    assert solve('20 1\n') == '-1\n'
    assert solve('5 5\n') == '25\n'
    assert solve('4 8\n') == '32\n'
    assert solve('11 3\n') == '-1\n'
    assert solve('9 4\n') == '36\n'
    assert solve('3 14\n') == '-1\n'
    assert solve('7 7\n') == '49\n'
    assert solve('16 4\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
