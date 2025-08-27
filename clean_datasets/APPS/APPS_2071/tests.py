import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2 3\n6 5 4\n') == '70\n'
    assert solve('3\n1 1000 10000\n10 100 100000\n') == '543210\n'
    assert solve('6\n12 8 12 17 20 5\n17 4 8 8 8 4\n') == '705\n'
    assert solve('6\n16 20 18 7 14 2\n17 12 4 10 7 4\n') == '741\n'
    assert solve('6\n4 1 12 9 3 11\n12 20 19 12 19 11\n') == '917\n'
    assert solve('1\n7\n5\n') == '5\n'
    assert solve('2\n1 2\n1 1\n') == '9\n'
    assert solve('1\n1\n1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
