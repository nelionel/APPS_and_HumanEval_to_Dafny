import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 8\n7 9 8 9\n') == '5\n'
    assert solve('3 8\n6 6 9\n') == '0\n'
    assert solve('8 5\n3 6 2 8 7 6 5 9\n') == '19\n'
    assert solve('33 3\n3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3 3\n') == '8589934591\n'
    print('OK')

if __name__ == '__main__':
    main()
