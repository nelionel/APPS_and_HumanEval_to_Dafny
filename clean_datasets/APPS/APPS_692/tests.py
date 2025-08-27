import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n2\n0\n') == '0.500000\n'
    assert solve('2\n2 3\n1 0\n') == '0.666667\n'
    assert solve('3\n2 4 4\n0 1 3\n') == '1.000000\n'
    assert solve('1\n16\n15\n') == '0.062500\n'
    assert solve('16\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16\n0 1 2 3 4 5 6 7 8 9 10 11 12 13 14 15\n') == '1.000000\n'
    assert solve('16\n5 6 9 13 13 15 9 10 2 6 10 11 12 7 4 8\n4 3 3 5 8 3 6 5 1 4 2 6 7 4 0 1\n') == '0.959707\n'
    assert solve('8\n15 3 7 11 14 10 16 2\n0 2 1 4 0 0 13 1\n') == '0.826840\n'
    assert solve('1\n7\n5\n') == '0.142857\n'
    assert solve('9\n6 12 3 10 15 14 6 9 3\n5 2 0 6 1 1 2 2 2\n') == '0.752381\n'
    assert solve('3\n9 12 6\n0 5 0\n') == '0.305556\n'
    assert solve('5\n3 3 13 5 10\n1 0 1 4 2\n') == '0.784615\n'
    assert solve('7\n3 15 11 4 12 15 12\n2 9 3 0 9 13 6\n') == '0.757576\n'
    assert solve('2\n13 3\n6 0\n') == '0.384615\n'
    assert solve('9\n15 9 7 4 14 14 2 11 13\n2 6 2 3 11 12 0 3 3\n') == '0.876790\n'
    assert solve('1\n15\n1\n') == '0.066667\n'
    assert solve('1\n6\n3\n') == '0.166667\n'
    assert solve('4\n3 8 9 4\n1 6 7 3\n') == '0.583333\n'
    assert solve('7\n15 9 9 2 6 8 3\n10 2 7 1 3 2 0\n') == '0.850000\n'
    assert solve('10\n9 8 7 7 16 3 10 13 5 6\n2 0 0 4 1 0 3 12 1 5\n') == '0.832418\n'
    assert solve('4\n10 15 2 9\n8 14 0 0\n') == '0.588889\n'
    print('OK')

if __name__ == '__main__':
    main()
