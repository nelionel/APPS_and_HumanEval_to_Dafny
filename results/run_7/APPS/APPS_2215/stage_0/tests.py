import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n1 3\n2 4\n2 5\n') == '01010\n'
    assert solve('6 3\n5 6\n1 4\n4 6\n') == '010101\n'
    assert solve('10 4\n3 3\n1 6\n9 9\n10 10\n') == '0101010101\n'
    assert solve('1 1\n1 1\n') == '0\n'
    assert solve('6 2\n1 6\n1 4\n') == '010101\n'
    assert solve('2 1\n1 2\n') == '01\n'
    print('OK')

if __name__ == '__main__':
    main()
