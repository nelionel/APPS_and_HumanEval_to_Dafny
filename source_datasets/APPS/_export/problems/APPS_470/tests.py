import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 3 7 3 20\n') == '26\n'
    assert solve('7 9 3 1 8\n') == '28\n'
    assert solve('10 10 10 10 10\n') == '20\n'
    assert solve('8 7 1 8 7\n') == '15\n'
    assert solve('7 7 7 8 8\n') == '16\n'
    assert solve('8 8 8 2 2\n') == '4\n'
    assert solve('8 8 2 2 2\n') == '6\n'
    assert solve('5 50 5 5 60\n') == '110\n'
    assert solve('100 100 100 100 100\n') == '200\n'
    assert solve('1 1 1 1 1\n') == '2\n'
    assert solve('29 29 20 20 20\n') == '58\n'
    assert solve('20 29 20 29 20\n') == '58\n'
    assert solve('31 31 20 20 20\n') == '60\n'
    assert solve('20 20 20 31 31\n') == '60\n'
    assert solve('20 31 20 31 20\n') == '60\n'
    assert solve('20 20 20 30 30\n') == '60\n'
    assert solve('30 30 20 20 20\n') == '60\n'
    assert solve('8 1 8 8 8\n') == '9\n'
    assert solve('1 1 1 8 1\n') == '9\n'
    assert solve('1 2 3 4 5\n') == '15\n'
    print('OK')

if __name__ == '__main__':
    main()
