import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 7 1 3 2 2\n') == '2\n'
    assert solve('5 5 2 3 1 1\n') == 'Poor Inna and pony!\n'
    assert solve('1 1 1 1 1 1\n') == '0\n'
    assert solve('23000 15500 100 333 9 1\n') == '15167\n'
    assert solve('33999 99333 33000 99000 3 9\n') == '333\n'
    assert solve('5 7 1 3 1 2\n') == '2\n'
    assert solve('1 100 1 50 1 50\n') == 'Poor Inna and pony!\n'
    assert solve('1000 1 1 1 1 500\n') == '0\n'
    assert solve('304 400 12 20 4 4\n') == '95\n'
    assert solve('1000000 1000000 1000000 1000000 1000000 1000000\n') == '0\n'
    assert solve('1000000 99999 12345 23456 23 54\n') == 'Poor Inna and pony!\n'
    assert solve('50000 100000 500 1000 500 1000\n') == '99\n'
    assert solve('50000 100000 500 1000 500 2000\n') == 'Poor Inna and pony!\n'
    assert solve('50000 100000 500 1000 500 500\n') == 'Poor Inna and pony!\n'
    assert solve('99999 99999 1 2 1 1\n') == 'Poor Inna and pony!\n'
    assert solve('5 4 2 3 2 2\n') == 'Poor Inna and pony!\n'
    assert solve('5 4 2 3 1 1\n') == '1\n'
    assert solve('5 5 1 3 1 2\n') == 'Poor Inna and pony!\n'
    assert solve('2347 2348 234 48 238 198\n') == 'Poor Inna and pony!\n'
    assert solve('1000000 2 2 2 2 1\n') == '499999\n'
    print('OK')

if __name__ == '__main__':
    main()
