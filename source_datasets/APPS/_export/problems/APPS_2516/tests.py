import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 3\n3543\n') == '6\n'
    assert solve('4 2\n2020\n') == '10\n'
    assert solve('20 11\n33883322005544116655\n') == '68\n'
    print('OK')

if __name__ == '__main__':
    main()
