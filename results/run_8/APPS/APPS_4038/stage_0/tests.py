import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 8 8 1 2 2 2 2 2 2 2 2 1 8 8 1\n') == 'YES\n1 2 2 1 \n2 8 8 2 \n2 8 8 2 \n1 2 2 1 \n'
    assert solve('3\n1 1 1 1 1 3 3 3 3\n') == 'YES\n1 3 1 \n3 1 3 \n1 3 1 \n'
    assert solve('4\n1 2 1 9 8 4 3 8 8 3 4 8 9 2 1 1\n') == 'NO\n'
    assert solve('1\n10\n') == 'YES\n10 \n'
    assert solve('2\n3 3 3 3\n') == 'YES\n3 3 \n3 3 \n'
    assert solve('7\n5 9 5 4 1 9 8 4 5 1 4 10 7 7 8 4 2 4 4 5 4 4 10 3 4 6 8 1 9 9 5 6 8 7 1 8 6 6 7 5 3 1 1 4 7 2 3 3 8\n') == 'YES\n1 3 4 2 4 3 1 \n4 5 6 5 6 5 4 \n7 8 9 10 9 8 7 \n1 4 8 7 8 4 1 \n7 8 9 10 9 8 7 \n4 5 6 5 6 5 4 \n1 3 4 2 4 3 1 \n'
    assert solve('7\n1 8 9 6 4 7 4 3 5 5 4 2 1 8 10 7 7 7 8 8 1 10 1 4 6 2 2 1 6 9 6 1 6 4 8 10 4 4 7 3 4 7 10 2 2 9 4 3 3\n') == 'NO\n'
    assert solve('3\n1 1 2 2 3 3 4 4 5\n') == 'NO\n'
    assert solve('4\n1 1 1 1 1 2 2 2 2 2 2 2 2 2 2 2\n') == 'NO\n'
    assert solve('3\n1 1 2 2 3 3 4 4 4\n') == 'NO\n'
    assert solve('5\n4 4 3 5 1 1 2 3 2 2 1 3 3 2 2 5 3 4 3 3 2 2 4 1 3\n') == 'YES\n1 2 4 2 1 \n3 3 5 3 3 \n2 4 2 4 2 \n3 3 5 3 3 \n1 2 4 2 1 \n'
    assert solve('5\n1 1 1 1 2 2 2 2 3 3 3 3 4 4 4 4 5 5 6 6 7 7 8 8 9\n') == 'YES\n1 2 6 2 1 \n3 4 8 4 3 \n5 7 9 7 5 \n3 4 8 4 3 \n1 2 6 2 1 \n'
    assert solve('2\n1000 1000 1000 1000\n') == 'YES\n1000 1000 \n1000 1000 \n'
    assert solve('3\n17 17 18 18 19 19 20 20 21\n') == 'NO\n'
    assert solve('3\n1 4 3 3 5 3 1 4 5\n') == 'NO\n'
    assert solve('3\n17 17 18 18 19 19 20 20 219\n') == 'NO\n'
    assert solve('3\n3 4 2 1 1 3 2 3 4\n') == 'NO\n'
    assert solve('3\n1 2 2 3 3 4 4 5 5\n') == 'NO\n'
    assert solve('3\n19 19 7 7 20 20 21 21 3\n') == 'NO\n'
    assert solve('3\n13 13 42 42 69 69 420 420 666\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
