import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2\n1 3\n') == '3\n2 3 3\n2 1 1\n'
    assert solve('5\n1 2\n1 3\n2 4\n2 5\n') == '9\n3 5 5\n4 3 3\n4 1 1\n4 2 2\n'
    assert solve('2\n1 2\n') == '1\n2 1 1\n'
    assert solve('4\n1 3\n1 4\n1 2\n') == '5\n3 4 4\n2 3 3\n2 1 1\n'
    assert solve('4\n2 1\n1 3\n3 4\n') == '6\n4 2 2\n4 1 1\n4 3 3\n'
    assert solve('4\n4 3\n3 2\n2 1\n') == '6\n4 1 1\n4 2 2\n4 3 3\n'
    assert solve('5\n2 1\n2 3\n2 4\n2 5\n') == '7\n1 4 4\n1 5 5\n3 1 1\n3 2 2\n'
    assert solve('5\n4 5\n4 1\n1 2\n2 3\n') == '10\n3 5 5\n3 4 4\n3 1 1\n3 2 2\n'
    assert solve('5\n1 4\n4 3\n3 2\n2 5\n') == '10\n5 1 1\n5 4 4\n5 3 3\n5 2 2\n'
    assert solve('6\n4 5\n4 1\n4 6\n4 2\n4 3\n') == '9\n1 5 5\n1 6 6\n1 3 3\n2 1 1\n2 4 4\n'
    assert solve('6\n6 5\n6 2\n2 3\n5 4\n4 1\n') == '15\n3 1 1\n3 4 4\n3 5 5\n3 6 6\n3 2 2\n'
    assert solve('6\n1 5\n5 4\n4 2\n2 6\n6 3\n') == '15\n3 1 1\n3 5 5\n3 4 4\n3 2 2\n3 6 6\n'
    assert solve('7\n7 5\n7 3\n7 6\n7 4\n7 1\n7 2\n') == '11\n1 5 5\n1 3 3\n1 6 6\n1 4 4\n2 1 1\n2 7 7\n'
    assert solve('7\n7 6\n7 5\n7 2\n7 1\n5 4\n5 3\n') == '15\n3 6 6\n3 2 2\n1 4 4\n3 1 1\n3 7 7\n3 5 5\n'
    assert solve('7\n2 7\n7 6\n6 5\n5 4\n4 1\n1 3\n') == '21\n2 3 3\n2 1 1\n2 4 4\n2 5 5\n2 6 6\n2 7 7\n'
    assert solve('8\n8 6\n8 7\n8 2\n8 5\n8 1\n8 4\n8 3\n') == '13\n1 6 6\n1 7 7\n1 5 5\n1 4 4\n1 3 3\n2 1 1\n2 8 8\n'
    assert solve('8\n6 3\n3 7\n6 1\n1 2\n3 5\n5 4\n2 8\n') == '26\n8 7 7\n4 8 8\n4 2 2\n4 1 1\n4 6 6\n4 3 3\n4 5 5\n'
    assert solve('8\n4 1\n1 3\n3 6\n6 2\n2 7\n7 5\n5 8\n') == '28\n8 4 4\n8 1 1\n8 3 3\n8 6 6\n8 2 2\n8 7 7\n8 5 5\n'
    assert solve('9\n3 2\n3 1\n3 8\n3 5\n3 6\n3 9\n3 4\n3 7\n') == '15\n1 8 8\n1 5 5\n1 6 6\n1 9 9\n1 4 4\n1 7 7\n2 1 1\n2 3 3\n'
    assert solve('9\n2 6\n6 1\n2 8\n6 7\n1 5\n7 3\n8 9\n5 4\n') == '30\n4 3 3\n4 7 7\n9 4 4\n9 5 5\n9 1 1\n9 6 6\n9 2 2\n9 8 8\n'
    print('OK')

if __name__ == '__main__':
    main()
