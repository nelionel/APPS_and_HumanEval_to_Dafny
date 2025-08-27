import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8 3\n5 4 2 6 5 1 9 2\n') == '20\n4 1 3\n'
    assert solve('5 1\n1 1 1 1 1\n') == '1\n5\n'
    assert solve('4 2\n1 2000 2000 2\n') == '4000\n2 2\n'
    assert solve('1 1\n2000\n') == '2000\n1\n'
    assert solve('1 1\n1234\n') == '1234\n1\n'
    assert solve('3 2\n1 1 1\n') == '2\n2 1\n'
    assert solve('4 2\n3 5 1 1\n') == '8\n1 3\n'
    assert solve('5 3\n5 5 6 7 1\n') == '18\n2 1 2\n'
    assert solve('6 4\n1 1 1 1 2 2\n') == '6\n3 1 1 1\n'
    assert solve('5 3\n5 5 6 6 4\n') == '17\n2 1 2\n'
    assert solve('16 15\n14 4 9 12 17 1 1 8 12 13 6 9 17 2 18 12\n') == '154\n1 1 1 1 1 2 1 1 1 1 1 1 1 1 1\n'
    assert solve('1 1\n1996\n') == '1996\n1\n'
    assert solve('5 3\n5 5 5 9 10\n') == '24\n3 1 1\n'
    assert solve('18 15\n18 2 13 1 18 3 2 18 18 20 9 2 20 20 4 20 9 12\n') == '204\n1 2 2 1 2 1 1 1 1 1 1 1 1 1 1\n'
    assert solve('5 3\n1 20 20 50 50\n') == '120\n3 1 1\n'
    assert solve('8 3\n15 14 11 19 17 14 14 8\n') == '51\n1 3 4\n'
    assert solve('5 2\n15 20 6 19 6\n') == '39\n2 3\n'
    assert solve('6 3\n5 5 5 5 6 9\n') == '20\n4 1 1\n'
    assert solve('5 3\n2 2 2 3 3\n') == '8\n3 1 1\n'
    assert solve('7 3\n2 2 2 2 2 3 3\n') == '8\n5 1 1\n'
    print('OK')

if __name__ == '__main__':
    main()
