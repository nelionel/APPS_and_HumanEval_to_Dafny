import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2\n1 2\n1 3\n2 4\n2 5\n4 6\n') == '20\n'
    assert solve('13 3\n1 2\n3 2\n4 2\n5 2\n3 6\n10 6\n6 7\n6 13\n5 8\n5 9\n9 11\n11 12\n') == '114\n'
    assert solve('3 5\n2 1\n3 1\n') == '3\n'
    assert solve('2 1\n1 2\n') == '1\n'
    assert solve('2 5\n2 1\n') == '1\n'
    assert solve('15 1\n12 9\n13 7\n1 3\n10 4\n9 2\n2 15\n11 4\n2 14\n10 8\n6 7\n12 5\n8 7\n3 10\n10 2\n') == '346\n'
    assert solve('4 2\n3 4\n2 4\n3 1\n') == '7\n'
    assert solve('12 3\n5 11\n10 11\n6 4\n8 9\n4 12\n10 7\n4 1\n3 1\n2 12\n9 4\n9 10\n') == '88\n'
    print('OK')

if __name__ == '__main__':
    main()
