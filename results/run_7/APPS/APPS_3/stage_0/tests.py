import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 5\n1 4\n4 5\n5 6\n6 7\n3 5\n') == '7\n'
    assert solve('4 3\n1 1\n2 2\n3 4\n') == '2\n'
    assert solve('4 4\n1 1\n2 2\n2 3\n3 4\n') == '3\n'
    assert solve('3 3\n1 3\n1 1\n2 2\n') == '3\n'
    assert solve('6 3\n1 6\n1 3\n4 6\n') == '6\n'
    assert solve('3 3\n1 1\n2 3\n2 3\n') == '2\n'
    assert solve('3 4\n1 3\n1 1\n2 2\n3 3\n') == '3\n'
    assert solve('233 3\n1 2\n2 3\n3 4\n') == '2\n'
    assert solve('5 3\n5 5\n1 3\n3 5\n') == '3\n'
    assert solve('4 5\n1 4\n1 1\n2 2\n3 3\n4 4\n') == '4\n'
    assert solve('10 3\n1 5\n5 10\n2 8\n') == '7\n'
    assert solve('8 4\n1 5\n1 5\n6 8\n6 8\n') == '8\n'
    assert solve('5000 4\n1 100\n2 100\n1000 1010\n1009 1012\n') == '111\n'
    assert solve('3 3\n1 3\n1 2\n2 3\n') == '3\n'
    assert solve('10 3\n1 2\n2 4\n5 7\n') == '3\n'
    assert solve('30 3\n27 27\n25 27\n15 17\n') == '3\n'
    assert solve('10 3\n1 10\n1 10\n2 9\n') == '10\n'
    assert solve('100 5\n20 25\n17 21\n24 28\n1 2\n30 33\n') == '14\n'
    assert solve('10 5\n1 5\n2 6\n3 7\n4 8\n5 9\n') == '9\n'
    assert solve('5 6\n1 5\n1 1\n2 2\n3 3\n4 4\n5 5\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
