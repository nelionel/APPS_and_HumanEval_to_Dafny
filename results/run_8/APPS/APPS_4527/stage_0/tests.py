import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n4\n1 5\n2 4\n2 3\n3 4\n5\n1 5\n2 3\n2 5\n3 5\n2 2\n3\n1 3\n2 4\n2 3\n7\n1 10\n2 8\n2 5\n3 4\n4 4\n6 8\n7 7\n') == '3\n4\n2\n7\n'
    assert solve('1\n1\n1 200000\n') == '1\n'
    assert solve('1\n1\n100000 100001\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
