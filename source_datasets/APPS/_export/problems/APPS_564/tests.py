import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\n1 1 1\n') == 'YES\n'
    assert solve('3 4\n3 1 3\n') == 'YES\n'
    assert solve('3 4\n4 4 4\n') == 'NO\n'
    assert solve('2 1\n1 10\n') == 'YES\n'
    assert solve('3 12\n5 6 6\n') == 'YES\n'
    assert solve('4 10\n6 3 8 7\n') == 'NO\n'
    assert solve('5 16\n3 3 2 7 9\n') == 'YES\n'
    assert solve('6 38\n9 10 3 8 10 6\n') == 'YES\n'
    assert solve('7 12\n4 4 5 2 2 4 9\n') == 'NO\n'
    assert solve('8 15\n8 10 4 2 10 9 7 6\n') == 'NO\n'
    assert solve('9 22\n1 3 5 9 7 6 1 10 1\n') == 'NO\n'
    assert solve('10 30\n9 10 4 5 5 7 1 7 7 2\n') == 'NO\n'
    assert solve('38 83\n9 9 3 10 2 4 6 10 9 5 1 8 7 4 7 2 6 5 3 1 10 8 4 8 3 7 1 2 7 6 8 6 5 2 3 1 1 2\n') == 'NO\n'
    assert solve('84 212\n6 2 3 1 2 7 5 1 7 2 9 10 9 5 2 5 4 10 9 9 1 9 8 8 9 4 9 4 8 2 1 8 4 5 10 7 6 2 1 10 10 7 9 4 5 9 5 10 10 3 6 6 4 4 4 8 5 4 9 1 9 9 1 7 9 2 10 9 10 8 3 3 9 3 9 10 1 8 9 2 6 9 7 2\n') == 'NO\n'
    assert solve('8 50\n8 8 8 4 4 6 10 10\n') == 'YES\n'
    assert solve('7 24\n1 4 9 1 2 3 6\n') == 'YES\n'
    assert solve('47 262\n3 7 6 4 10 3 5 7 2 9 3 2 2 10 8 7 3 10 6 3 1 1 4 10 2 9 2 10 6 4 3 6 3 6 9 7 8 8 3 3 10 5 2 10 7 10 9\n') == 'YES\n'
    assert solve('42 227\n3 6 1 9 4 10 4 10 7 8 10 10 8 7 10 4 6 8 7 7 6 9 3 6 5 5 2 7 2 7 4 4 6 6 4 3 9 3 6 4 7 2\n') == 'NO\n'
    assert solve('97 65\n3 10 2 6 1 4 7 5 10 3 10 4 5 5 1 6 10 7 4 5 3 9 9 8 6 9 2 3 6 8 5 5 5 5 5 3 10 4 1 8 8 9 8 4 1 4 9 3 6 3 1 4 8 3 10 8 6 4 5 4 3 2 2 4 3 6 4 6 2 3 3 3 7 5 1 8 1 4 5 1 1 6 4 2 1 7 8 6 1 1 5 6 5 10 6 7 5\n') == 'NO\n'
    assert solve('94 279\n2 5 9 5 10 3 1 8 1 7 1 8 1 6 7 8 4 9 5 10 3 7 6 8 8 5 6 8 10 9 4 1 3 3 4 7 8 2 6 6 5 1 3 7 1 7 2 2 2 8 4 1 1 5 9 4 1 2 3 10 1 4 9 9 6 8 8 1 9 10 4 1 8 5 8 9 4 8 2 1 1 9 4 5 6 1 2 5 6 7 3 1 4 6\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
