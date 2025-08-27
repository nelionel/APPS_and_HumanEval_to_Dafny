import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 1\n') == '2 1\n'
    assert solve('2 4\n') == '3 2\n'
    assert solve('1 1\n') == '0 1\n'
    assert solve('2 1\n') == '1 1\n'
    assert solve('4 4\n') == '3 4\n'
    assert solve('10 7\n') == '9 7\n'
    assert solve('5 13\n') == '12 5\n'
    assert solve('7 11\n') == '10 7\n'
    assert solve('1 2\n') == '1 1\n'
    assert solve('10 10\n') == '9 10\n'
    assert solve('50 30\n') == '49 30\n'
    assert solve('80 120\n') == '119 80\n'
    assert solve('304 122\n') == '303 122\n'
    assert solve('500 800\n') == '799 500\n'
    assert solve('900 1000\n') == '999 900\n'
    assert solve('1 1000\n') == '999 1\n'
    assert solve('997 9\n') == '996 9\n'
    assert solve('341 678\n') == '677 341\n'
    assert solve('784 913\n') == '912 784\n'
    assert solve('57 888\n') == '887 57\n'
    print('OK')

if __name__ == '__main__':
    main()
