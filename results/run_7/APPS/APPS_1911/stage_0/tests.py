import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6 3\n4 8 15 16 23 42\n') == '12\n'
    assert solve('4 4\n1 3 3 7\n') == '0\n'
    assert solve('8 1\n1 1 2 3 5 8 13 21\n') == '20\n'
    assert solve('1 1\n1\n') == '0\n'
    assert solve('5 2\n3 3 4 5 6\n') == '2\n'
    assert solve('1 1\n20\n') == '0\n'
    assert solve('1 1\n56\n') == '0\n'
    assert solve('1 1\n4\n') == '0\n'
    assert solve('5 3\n99 101 103 105 107\n') == '4\n'
    assert solve('1 1\n2\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
