import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 8 16\n3 5 2 9 8 7\n') == 'Yes\n4 2\n3 1 2 6\n5 4\n'
    assert solve('4 20 32\n21 11 11 12\n') == 'Yes\n1 3\n1\n2 3 4\n'
    assert solve('4 11 32\n5 5 16 16\n') == 'No\n'
    assert solve('5 12 20\n7 8 4 11 9\n') == 'No\n'
    assert solve('2 1 1\n1 1\n') == 'Yes\n1 1\n1\n2\n'
    assert solve('2 1 1\n1 1000000\n') == 'Yes\n1 1\n1\n2\n'
    assert solve('2 1 1\n1000000000 1000000000\n') == 'Yes\n1 1\n1\n2\n'
    assert solve('2 1 2\n1 1\n') == 'No\n'
    assert solve('15 250 200\n71 2 77 69 100 53 54 40 73 32 82 58 24 82 41\n') == 'Yes\n11 3\n13 10 8 15 6 7 12 4 1 9 3\n11 14 5\n'
    assert solve('4 12 11\n4 4 6 11\n') == 'Yes\n3 1\n1 2 3\n4\n'
    print('OK')

if __name__ == '__main__':
    main()
