import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4\n1 2\n2 3\n3 4\n4 1\n') == '4\n'
    assert solve('7 0\n') == '0\n'
    assert solve('3 1\n1 3\n') == '1\n'
    assert solve('7 21\n1 2\n1 3\n1 4\n1 5\n1 6\n1 7\n2 3\n2 4\n2 5\n2 6\n2 7\n3 4\n3 5\n3 6\n3 7\n4 5\n4 6\n4 7\n5 6\n5 7\n6 7\n') == '16\n'
    assert solve('4 4\n4 2\n2 3\n3 4\n2 1\n') == '4\n'
    assert solve('5 7\n4 3\n3 2\n1 4\n5 3\n5 2\n4 5\n1 5\n') == '7\n'
    assert solve('6 9\n2 5\n3 6\n1 2\n1 4\n2 6\n6 1\n3 4\n1 3\n5 3\n') == '9\n'
    assert solve('7 5\n5 6\n3 7\n7 2\n4 2\n1 4\n') == '5\n'
    assert solve('7 14\n7 3\n2 4\n2 1\n2 5\n5 3\n6 7\n4 7\n5 4\n7 5\n4 3\n4 1\n6 1\n6 3\n3 1\n') == '13\n'
    assert solve('7 15\n4 6\n7 3\n3 1\n6 5\n2 7\n3 6\n7 6\n2 6\n7 5\n3 5\n5 4\n4 7\n2 1\n2 4\n2 3\n') == '14\n'
    assert solve('7 18\n1 5\n5 7\n1 3\n1 6\n4 5\n3 7\n6 7\n4 7\n2 7\n1 2\n7 1\n5 6\n6 2\n4 2\n5 3\n3 6\n4 6\n4 3\n') == '16\n'
    assert solve('7 14\n2 7\n5 7\n3 4\n4 2\n2 3\n4 1\n6 5\n4 7\n6 2\n6 1\n5 3\n5 1\n7 6\n3 1\n') == '13\n'
    assert solve('7 11\n4 7\n6 4\n5 1\n1 4\n5 4\n1 2\n3 4\n4 2\n6 1\n3 1\n7 1\n') == '10\n'
    assert solve('7 18\n3 2\n5 3\n6 7\n7 3\n5 4\n4 6\n2 4\n7 1\n5 6\n5 2\n5 1\n3 4\n7 4\n6 1\n3 6\n7 2\n1 3\n1 2\n') == '15\n'
    assert solve('7 17\n1 7\n5 6\n6 3\n1 2\n1 6\n3 4\n6 7\n4 5\n1 3\n1 5\n4 1\n5 2\n3 5\n4 6\n7 5\n7 2\n6 2\n') == '14\n'
    assert solve('1 0\n') == '0\n'
    assert solve('2 0\n') == '0\n'
    assert solve('2 1\n2 1\n') == '1\n'
    assert solve('3 0\n') == '0\n'
    assert solve('3 2\n2 3\n1 3\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
