import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 6 3\n') == '5\n'
    assert solve('11 5 5\n') == '6\n'
    assert solve('100 100 100\n') == '0\n'
    assert solve('2 5 6\n') == '4\n'
    assert solve('5 2 1\n') == '4\n'
    assert solve('7 9 7\n') == '2\n'
    assert solve('2 5 5\n') == '3\n'
    assert solve('82 84 17\n') == '67\n'
    assert solve('56 32 2\n') == '54\n'
    assert solve('28 37 57\n') == '29\n'
    assert solve('39 18 11\n') == '28\n'
    assert solve('1 100 10\n') == '99\n'
    print('OK')

if __name__ == '__main__':
    main()
