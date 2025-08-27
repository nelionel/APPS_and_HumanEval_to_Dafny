import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n5 2 4 7\n') == '167\n'
    assert solve('3\n123456789 214365879 987654321\n') == '582491518\n'
    assert solve('1\n1\n') == '1\n'
    assert solve('2\n1 1000000000\n') == '999999988\n'
    assert solve('8\n2 5 4 9 7 1 6 3\n') == '2032\n'
    assert solve('8\n6 4 5 8 2 9 10 7\n') == '2432\n'
    assert solve('8\n3 8 10 6 7 5 2 9\n') == '2447\n'
    assert solve('8\n9 1 4 10 7 5 8 6\n') == '2436\n'
    assert solve('8\n5 1 6 2 3 7 8 4\n') == '1790\n'
    assert solve('8\n10 8 5 1 4 2 3 6\n') == '1732\n'
    assert solve('8\n8 5 2 3 7 1 6 10\n') == '1894\n'
    assert solve('8\n7 8 1 5 10 6 3 4\n') == '2242\n'
    assert solve('8\n9 8 4 5 6 1 7 10\n') == '2196\n'
    assert solve('8\n2 3 10 5 9 1 4 7\n') == '2232\n'
    print('OK')

if __name__ == '__main__':
    main()
