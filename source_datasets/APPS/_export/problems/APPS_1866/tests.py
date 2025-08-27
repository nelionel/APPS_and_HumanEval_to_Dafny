import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '2\n1 2\n2 3\n'
    assert solve('4\n') == '8\n1 2\n3 4\n1 3\n2 4\n1 2\n3 4\n1 3\n2 4\n'
    assert solve('1\n') == '0\n'
    assert solve('2\n') == '2\n1 2\n1 2\n'
    assert solve('5\n') == '8\n1 2\n3 4\n1 3\n2 4\n2 3\n4 5\n2 4\n3 5\n'
    assert solve('6\n') == '8\n1 2\n3 4\n1 3\n2 4\n3 4\n5 6\n3 5\n4 6\n'
    assert solve('7\n') == '8\n1 2\n3 4\n1 3\n2 4\n4 5\n6 7\n4 6\n5 7\n'
    assert solve('8\n') == '24\n1 2\n3 4\n1 3\n2 4\n5 6\n7 8\n5 7\n6 8\n1 5\n2 6\n3 7\n4 8\n1 2\n3 4\n1 3\n2 4\n5 6\n7 8\n5 7\n6 8\n1 5\n2 6\n3 7\n4 8\n'
    assert solve('9\n') == '24\n1 2\n3 4\n1 3\n2 4\n5 6\n7 8\n5 7\n6 8\n1 5\n2 6\n3 7\n4 8\n2 3\n4 5\n2 4\n3 5\n6 7\n8 9\n6 8\n7 9\n2 6\n3 7\n4 8\n5 9\n'
    assert solve('10\n') == '24\n1 2\n3 4\n1 3\n2 4\n5 6\n7 8\n5 7\n6 8\n1 5\n2 6\n3 7\n4 8\n3 4\n5 6\n3 5\n4 6\n7 8\n9 10\n7 9\n8 10\n3 7\n4 8\n5 9\n6 10\n'
    print('OK')

if __name__ == '__main__':
    main()
