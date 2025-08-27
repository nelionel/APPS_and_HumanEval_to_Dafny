import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3 2 3\n') == '4\n'
    assert solve('5 3 100 1\n') == '5\n'
    assert solve('10000 10000 1 1\n') == '100000000\n'
    assert solve('1 1 10000 10000\n') == '1\n'
    assert solve('300 300 21 23\n') == '196\n'
    assert solve('300 2 37 51\n') == '6\n'
    assert solve('2 400 23 57\n') == '1\n'
    assert solve('1 1 1 1\n') == '1\n'
    assert solve('10000 10000 3 2\n') == '16670000\n'
    assert solve('1 2 1 2\n') == '1\n'
    assert solve('1 1 2 2\n') == '1\n'
    assert solve('1 1 10 10\n') == '1\n'
    assert solve('5324 5439 32 13\n') == '69622\n'
    assert solve('9000 1 2432 1\n') == '9000\n'
    assert solve('230 1234 9124 23\n') == '10\n'
    assert solve('11 1 1 1\n') == '11\n'
    assert solve('6246 8489 1227 9\n') == '4858\n'
    assert solve('9 20 5 7\n') == '6\n'
    print('OK')

if __name__ == '__main__':
    main()
