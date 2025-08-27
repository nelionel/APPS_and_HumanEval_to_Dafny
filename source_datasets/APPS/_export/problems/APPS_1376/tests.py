import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 1 2 2 3 3\n') == '9\n'
    assert solve('2\n2 1 1 2\n') == '5\n'
    assert solve('4\n4 1 3 2 2 3 1 4\n') == '17\n'
    assert solve('1\n1 1\n') == '1\n'
    assert solve('2\n2 2 1 1\n') == '9\n'
    assert solve('3\n1 3 3 2 1 2\n') == '13\n'
    assert solve('4\n3 2 1 1 4 2 3 4\n') == '15\n'
    assert solve('5\n5 2 1 2 3 5 4 3 1 4\n') == '37\n'
    assert solve('6\n4 2 3 5 2 5 1 6 6 4 3 1\n') == '53\n'
    assert solve('2\n1 1 2 2\n') == '5\n'
    assert solve('3\n3 2 1 1 3 2\n') == '10\n'
    assert solve('4\n2 4 3 1 1 3 2 4\n') == '18\n'
    assert solve('5\n3 1 2 5 1 5 3 2 4 4\n') == '32\n'
    assert solve('6\n6 4 5 2 6 4 3 3 1 2 1 5\n') == '52\n'
    assert solve('7\n4 2 3 2 7 1 3 1 4 7 5 5 6 6\n') == '57\n'
    assert solve('8\n4 5 7 8 2 7 6 3 6 1 1 3 5 8 4 2\n') == '74\n'
    assert solve('9\n1 3 6 1 4 9 2 8 3 4 8 7 5 7 2 5 9 6\n') == '89\n'
    assert solve('10\n8 8 3 9 7 1 9 6 10 6 4 2 7 3 4 10 5 5 1 2\n') == '123\n'
    print('OK')

if __name__ == '__main__':
    main()
