import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2 -5\n') == '3\n'
    assert solve('5 1 3\n') == '4\n'
    assert solve('3 2 7\n') == '3\n'
    assert solve('1 1 0\n') == '1\n'
    assert solve('1 1 -1\n') == '1\n'
    assert solve('1 1 1\n') == '1\n'
    assert solve('100 1 -1\n') == '100\n'
    assert solve('100 54 100\n') == '54\n'
    assert solve('100 37 -100\n') == '37\n'
    assert solve('99 41 0\n') == '41\n'
    assert solve('97 37 -92\n') == '42\n'
    assert solve('99 38 59\n') == '97\n'
    assert solve('35 34 1\n') == '35\n'
    assert solve('48 1 -1\n') == '48\n'
    assert solve('87 65 -76\n') == '76\n'
    assert solve('76 26 29\n') == '55\n'
    assert solve('100 65 0\n') == '65\n'
    assert solve('2 1 100\n') == '1\n'
    assert solve('3 2 -100\n') == '1\n'
    assert solve('1 1 100\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
