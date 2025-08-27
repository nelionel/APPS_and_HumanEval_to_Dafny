import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 5\n1 2 2 4 2 3\n') == '3\n'
    assert solve('7 5\n3 3 2 1 1 1 3\n') == '4\n'
    assert solve('1 1\n1\n') == '0\n'
    assert solve('1 1\n1000000000\n') == '0\n'
    assert solve('2 1\n1 1\n') == '0\n'
    assert solve('2 1\n1 1000000000\n') == '0\n'
    assert solve('2 1\n1 2\n') == '0\n'
    assert solve('2 2\n1 1\n') == '0\n'
    assert solve('2 2\n1 123\n') == '122\n'
    assert solve('8 6\n4 5 1 2 3 5 3 3\n') == '5\n'
    assert solve('8 6\n893967334 893967335 893967331 893967332 893967333 893967335 893967333 893967333\n') == '5\n'
    assert solve('6 3\n1 10 10 10 10 20\n') == '0\n'
    assert solve('4 2\n10 20 20 30\n') == '0\n'
    assert solve('4 2\n5 10 10 20\n') == '0\n'
    assert solve('21 6\n12 15 14 4 4 7 2 4 11 1 15 4 12 11 12 8 11 12 3 4 4\n') == '0\n'
    assert solve('11 3\n1 1 2 3 4 5 5 5 6 7 8\n') == '0\n'
    assert solve('10 4\n1 2 3 5 5 5 5 10 11 12\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
