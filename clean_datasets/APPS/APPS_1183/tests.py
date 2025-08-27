import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n6 2\n3 1 1 5 7 10\n1 100\n100\n11 1\n1 1 1 1 1 1 1 1 1 1 1\n1 1\n1\n4 57\n80 60 40 20\n') == '5\n101\n2\n2\n60\n'
    assert solve('5\n1 1\n2\n2 1\n1 1\n4 1\n3 1 3 1\n1 100\n1\n1 100\n2\n') == '2\n2\n3\n101\n101\n'
    assert solve('1\n3 3\n4 5 6\n') == '6\n'
    assert solve('1\n5 1\n1 3 4 6 6\n') == '4\n'
    assert solve('1\n4 5\n6 6 7 7\n') == '7\n'
    assert solve('1\n9 1\n1 2 3 4 5 7 8 9 10\n') == '10\n'
    assert solve('1\n5 3\n1 3 6 7 8\n') == '8\n'
    assert solve('1\n3 1\n1 3 4\n') == '4\n'
    assert solve('1\n6 1\n1 3 4 5 6 7\n') == '7\n'
    assert solve('1\n5 10\n2 11 13 14 15\n') == '15\n'
    assert solve('1\n5 1\n1 2 4 5 6\n') == '6\n'
    assert solve('1\n4 1\n1 3 4 5\n') == '5\n'
    assert solve('1\n2 1\n2 3\n') == '3\n'
    assert solve('1\n2 2\n3 4\n') == '4\n'
    assert solve('1\n4 3\n4 5 6 7\n') == '7\n'
    assert solve('1\n3 3\n1 2 6\n') == '6\n'
    assert solve('1\n6 2\n1 3 4 6 7 8\n') == '8\n'
    assert solve('1\n5 2\n3 4 5 6 7\n') == '7\n'
    assert solve('1\n1 5\n6\n') == '6\n'
    assert solve('1\n2 4\n6 5\n') == '6\n'
    print('OK')

if __name__ == '__main__':
    main()
