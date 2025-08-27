import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 2\n11 11\n9 11\n7 8\n8 9\n7 8\n9 11\n7 9\n') == '3\n1 4 7 \n'
    assert solve('5 1\n29 30\n30 30\n29 29\n28 30\n30 30\n') == '3\n1 2 4 \n'
    assert solve('6 1\n2 3\n3 3\n2 3\n2 2\n2 3\n2 3\n') == '4\n1 3 5 6 \n'
    print('OK')

if __name__ == '__main__':
    main()
