import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9\n1 3 3 6 7 6 8 8 9\n') == '4\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('10\n1 3 4 5 5 6 7 8 9 10\n') == '7\n'
    assert solve('10\n4 9 4 10 6 8 9 8 9 10\n') == '1\n'
    assert solve('15\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15\n') == '15\n'
    assert solve('17\n9 4 3 6 7 6 8 8 9 10 11 12 13 14 15 16 17\n') == '9\n'
    assert solve('13\n1 2 3 4 5 6 7 8 9 10 11 12 13\n') == '13\n'
    assert solve('12\n1 2 3 4 5 6 7 8 9 10 11 12\n') == '12\n'
    assert solve('11\n1 2 3 4 5 6 7 8 9 10 11\n') == '11\n'
    assert solve('4\n1 2 4 4\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
