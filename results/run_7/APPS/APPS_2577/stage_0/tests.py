import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 2\n1 2\n4 5\n7 8\n2 2\n1 1\n3 3\n2 2\n1 3\n2 2\n') == '2 3 \n5 6 \n8 9 \n2 1 \n3 4 \n2 3 \n3 2 \n'
    assert solve('1\n10 10\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n1 1 1 1 1 1 1 1 1 1\n') == '2 1 2 1 2 1 2 1 2 1 \n1 2 1 2 1 2 1 2 1 2 \n2 1 2 1 2 1 2 1 2 1 \n1 2 1 2 1 2 1 2 1 2 \n2 1 2 1 2 1 2 1 2 1 \n1 2 1 2 1 2 1 2 1 2 \n2 1 2 1 2 1 2 1 2 1 \n1 2 1 2 1 2 1 2 1 2 \n2 1 2 1 2 1 2 1 2 1 \n1 2 1 2 1 2 1 2 1 2 \n'
    print('OK')

if __name__ == '__main__':
    main()
