import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('20 3\n5 10 15\n') == '10\n'
    assert solve('20 3\n0 5 15\n') == '10\n'
    print('OK')

if __name__ == '__main__':
    main()
