import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n6 1\n100010\n6 2\n000000\n5 1\n10101\n3 1\n001\n2 2\n00\n1 1\n0\n') == '1\n2\n0\n1\n1\n1\n'
    assert solve('7\n4 4\n0100\n4 4\n0100\n4 4\n0100\n4 4\n0100\n4 4\n0100\n4 4\n0100\n4 4\n0100\n') == '0\n0\n0\n0\n0\n0\n0\n'
    assert solve('1\n13 5\n0000000000000\n') == '3\n'
    assert solve('3\n1 1\n0\n2 2\n00\n3 2\n000\n') == '1\n1\n1\n'
    assert solve('4\n1 1\n0\n1 1\n0\n1 1\n0\n1 1\n0\n') == '1\n1\n1\n1\n'
    assert solve('5\n1 1\n0\n1 1\n0\n1 1\n0\n1 1\n0\n1 1\n0\n') == '1\n1\n1\n1\n1\n'
    assert solve('1\n12 5\n000000000000\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
