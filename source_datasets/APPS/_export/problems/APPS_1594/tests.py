import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 2\n2 8\n1 16\n') == '1\n1\n'
    assert solve('4 9\n1 2\n2 1\n1 1\n2 2\n1 2 3 4 5 6 7 8 9\n') == '1\n1\n2\n2\n3\n4\n4\n4\n4\n'
    assert solve('3 3\n2 8\n5 1\n10 5\n13 16 62\n') == '1\n1\n3\n'
    assert solve('4 4\n2 8\n2 2\n6 3\n8 7\n13 23 29 85\n') == '1\n3\n3\n4\n'
    assert solve('5 5\n9 6\n8 7\n2 9\n10 3\n8 10\n69 95 146 162 177\n') == '2\n2\n4\n5\n5\n'
    assert solve('6 6\n4 9\n8 5\n3 8\n8 10\n4 2\n10 9\n15 45 97 197 231 265\n') == '1\n2\n3\n6\n6\n6\n'
    assert solve('7 7\n1 10\n1 1\n7 2\n4 9\n10 4\n5 5\n7 1\n48 71 86 87 110 113 127\n') == '4\n5\n5\n5\n6\n6\n7\n'
    assert solve('8 8\n4 6\n10 9\n5 1\n8 7\n4 7\n2 6\n5 3\n1 10\n21 91 93 142 145 157 181 206\n') == '1\n2\n2\n4\n4\n4\n5\n6\n'
    assert solve('9 9\n2 5\n7 1\n8 2\n8 8\n8 8\n4 4\n6 10\n10 9\n2 9\n1 10 36 48 76 151 229 276 310\n') == '1\n1\n4\n4\n4\n5\n7\n8\n8\n'
    assert solve('10 10\n3 1\n2 7\n5 1\n7 2\n9 10\n9 5\n2 5\n4 10\n9 9\n1 9\n26 34 37 141 146 201 239 245 296 299\n') == '4\n4\n5\n6\n6\n8\n9\n9\n9\n9\n'
    assert solve('2 3\n1 500000000\n1 500000000\n499999999 500000000 500000001\n') == '1\n1\n2\n'
    assert solve('2 3\n500000000 1\n1 500000000\n499999999 500000000 500000001\n') == '1\n1\n2\n'
    assert solve('2 3\n500000000 1\n500000000 1\n499999999 500000000 500000001\n') == '1\n1\n2\n'
    assert solve('3 1\n2 50\n1 50\n1 50\n160\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
