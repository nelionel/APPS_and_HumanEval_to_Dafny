import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n5\n1 1 2 2 1\n6\n2 3 4 5 6 7\n6\n1 5 4 5 1 9\n5\n1 2 3 5 6\n') == '6\n1\n6\n4\n'
    assert solve('8\n1\n1\n1\n2\n1\n3\n1\n4\n1\n5\n1\n6\n1\n7\n1\n8\n') == '2\n1\n1\n1\n1\n1\n1\n1\n'
    assert solve('2\n2\n179 57\n2\n444 1329\n') == '1\n1\n'
    print('OK')

if __name__ == '__main__':
    main()
