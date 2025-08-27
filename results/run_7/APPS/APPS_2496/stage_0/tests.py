import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 4 5\n') == 'pairwise coprime\n'
    assert solve('3\n6 10 15\n') == 'setwise coprime\n'
    assert solve('3\n6 10 16\n') == 'not coprime\n'
    print('OK')

if __name__ == '__main__':
    main()
