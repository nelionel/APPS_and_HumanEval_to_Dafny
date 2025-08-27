import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 2\n1 0 1 1 1 1\n2 10\n4 7\n') == '=\n'
    assert solve('3 3\n1 0 2\n2 5\n2 4\n') == '<\n'
    assert solve('7 16\n15 15 4 0 0 7 10\n7 9\n4 8 0 3 1 5 0\n') == '>\n'
    assert solve('2 2\n1 0\n2 3\n1 0\n') == '<\n'
    assert solve('2 2\n1 0\n1 3\n1\n') == '>\n'
    assert solve('10 2\n1 0 1 0 1 0 1 0 1 0\n10 3\n2 2 2 2 2 2 2 2 2 2\n') == '<\n'
    assert solve('10 16\n15 15 4 0 0 0 0 7 10 9\n7 9\n4 8 0 3 1 5 0\n') == '>\n'
    assert solve('5 5\n4 4 4 4 4\n4 6\n5 5 5 5\n') == '>\n'
    assert solve('2 8\n1 0\n4 2\n1 0 0 0\n') == '=\n'
    assert solve('5 2\n1 0 0 0 1\n6 8\n1 4 7 2 0 0\n') == '<\n'
    assert solve('6 7\n1 1 2 1 2 1\n6 6\n2 3 2 2 2 2\n') == '=\n'
    assert solve('9 35\n34 3 20 29 27 30 2 8 5\n7 33\n17 3 22 31 1 11 6\n') == '>\n'
    assert solve('1 8\n5\n9 27\n23 23 23 23 23 23 23 23 23\n') == '<\n'
    assert solve('4 7\n3 0 6 6\n3 11\n7 10 10\n') == '>\n'
    assert solve('1 40\n1\n2 5\n1 0\n') == '<\n'
    assert solve('1 36\n35\n4 5\n2 4 4 1\n') == '<\n'
    assert solve('1 30\n1\n1 31\n1\n') == '=\n'
    assert solve('1 3\n1\n1 2\n1\n') == '=\n'
    assert solve('1 2\n1\n1 40\n1\n') == '=\n'
    assert solve('6 29\n1 1 1 1 1 1\n10 21\n1 1 1 1 1 1 1 1 1 1\n') == '<\n'
    print('OK')

if __name__ == '__main__':
    main()
