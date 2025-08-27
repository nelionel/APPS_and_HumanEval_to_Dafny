import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\n10\n2\n4\n6\n7\n13\n') == '2 4 1 3 6 8 5 9 7 10 \n-1\n2 4 1 3 \n2 4 1 5 3 6 \n2 4 1 5 7 3 6 \n2 4 1 3 6 8 5 7 10 12 9 13 11 \n'
    assert solve('7\n4\n3\n5\n4\n4\n4\n4\n') == '2 4 1 3 \n-1\n2 4 1 5 3 \n2 4 1 3 \n2 4 1 3 \n2 4 1 3 \n2 4 1 3 \n'
    print('OK')

if __name__ == '__main__':
    main()
