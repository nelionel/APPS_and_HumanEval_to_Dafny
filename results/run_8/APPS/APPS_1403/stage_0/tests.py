import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 1\n101 53 42 102 101 55 54\n') == '3\n'
    assert solve('6 5\n20 15 10 15 20 25\n') == '1\n'
    assert solve('7 1000000\n1 1 1 1 1 1 1\n') == '7\n'
    assert solve('1 1\n1\n') == '1\n'
    assert solve('1 4\n8\n') == '1\n'
    assert solve('10 1\n1 2 3 5 6 8 10 11 9 4\n') == '2\n'
    assert solve('9 2\n1 6 1 5 5 8 6 8 7\n') == '4\n'
    assert solve('15 1\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1\n') == '15\n'
    assert solve('2 1000000\n1 1000000\n') == '1\n'
    assert solve('7 2\n1 5 5 8 9 8 8\n') == '4\n'
    assert solve('10 1\n2 6 3 4 2 4 4 3 2 1\n') == '4\n'
    assert solve('4 1\n2 2 1 1\n') == '2\n'
    assert solve('10 1\n6 3 1 3 6 4 1 3 6 4\n') == '7\n'
    assert solve('2 1\n1 1\n') == '2\n'
    assert solve('2 1\n1 2\n') == '1\n'
    assert solve('8 2\n3 13 9 8 3 13 9 14\n') == '5\n'
    assert solve('8 1000000\n1 1 5 1000000 1000000 2 2 2\n') == '2\n'
    assert solve('2 1\n999152 999153\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
