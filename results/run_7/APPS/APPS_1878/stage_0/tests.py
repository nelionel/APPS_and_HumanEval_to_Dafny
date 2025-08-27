import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 1 2 3\n2 2 3 3\n') == '10\n'
    assert solve('2\n1 1 3 3\n1 1 3 3\n') == '18\n'
    assert solve('5\n4 11 20 15\n7 5 12 20\n10 8 16 12\n7 5 12 15\n2 2 20 13\n') == '510\n'
    assert solve('5\n4 11 20 20\n6 11 20 16\n5 2 19 15\n11 3 18 15\n3 2 14 11\n') == '694\n'
    assert solve('5\n1 1 1 100\n1 1 1 100\n1 1 1 100\n1 1 1 100\n1 1 1 100\n') == '500\n'
    assert solve('1\n1 1 1 1\n') == '1\n'
    assert solve('1\n100 100 100 100\n') == '1\n'
    assert solve('1\n1 1 1 100\n') == '100\n'
    assert solve('3\n1 1 1 1\n1 2 1 2\n1 3 1 3\n') == '3\n'
    assert solve('1\n1 1 100 100\n') == '10000\n'
    print('OK')

if __name__ == '__main__':
    main()
