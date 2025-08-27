import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n5 1 4\n2 3\n1 5\n') == '14\n'
    assert solve('10 3\n1 8 5 7 100 4 52 33 13 5\n3 10\n4 30\n1 4\n') == '338\n'
    assert solve('3 2\n100 100 100\n3 99\n3 99\n') == '300\n'
    assert solve('11 3\n1 1 1 1 1 1 1 1 1 1 1\n3 1000000000\n4 1000000000\n3 1000000000\n') == '10000000001\n'
    print('OK')

if __name__ == '__main__':
    main()
