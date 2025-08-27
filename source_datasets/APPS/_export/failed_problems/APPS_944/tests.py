import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 2\n3 4\n3 2\n') == '2\n2 1 2 \n1 3 \n'
    assert solve('6\n3 4\n5 4\n3 2\n1 3\n4 6\n') == '3\n1 1 \n2 2 3 \n2 4 5 \n'
    assert solve('8\n1 3\n1 6\n3 4\n6 2\n5 6\n6 7\n7 8\n') == '4\n3 2 3 7 \n2 1 4 \n1 5 \n1 6 \n'
    assert solve('5\n1 2\n1 3\n1 4\n1 5\n') == '4\n1 1 \n1 2 \n1 3 \n1 4 \n'
    assert solve('2\n1 2\n') == '1\n1 1 \n'
    assert solve('2\n2 1\n') == '1\n1 1 \n'
    assert solve('3\n1 2\n3 2\n') == '2\n1 1 \n1 2 \n'
    assert solve('3\n1 3\n2 3\n') == '2\n1 1 \n1 2 \n'
    assert solve('4\n1 4\n1 2\n4 3\n') == '2\n1 1 \n2 2 3 \n'
    assert solve('4\n1 2\n1 3\n1 4\n') == '3\n1 1 \n1 2 \n1 3 \n'
    assert solve('6\n1 2\n1 3\n1 4\n3 5\n4 6\n') == '3\n3 1 4 5 \n1 2 \n1 3 \n'
    assert solve('6\n1 2\n1 3\n1 4\n3 5\n3 6\n') == '3\n2 1 4 \n1 2 \n2 3 5 \n'
    assert solve('8\n1 2\n2 3\n3 4\n1 5\n5 6\n6 7\n1 8\n') == '3\n3 1 3 5 \n3 2 4 6 \n1 7 \n'
    assert solve('10\n4 1\n9 5\n6 8\n4 9\n3 10\n2 8\n9 3\n10 7\n8 7\n') == '3\n4 1 3 7 8 \n3 2 5 6 \n2 4 9 \n'
    assert solve('10\n2 4\n6 10\n10 3\n7 4\n7 9\n8 2\n3 1\n4 5\n2 6\n') == '3\n4 1 2 5 7 \n3 3 4 6 \n2 8 9 \n'
    assert solve('2\n2 1\n') == '1\n1 1 \n'
    assert solve('3\n3 2\n1 2\n') == '2\n1 1 \n1 2 \n'
    assert solve('3\n3 1\n1 2\n') == '2\n1 1 \n1 2 \n'
    assert solve('3\n2 1\n3 2\n') == '2\n1 1 \n1 2 \n'
    assert solve('3\n1 2\n1 3\n') == '2\n1 1 \n1 2 \n'
    print('OK')

if __name__ == '__main__':
    main()
