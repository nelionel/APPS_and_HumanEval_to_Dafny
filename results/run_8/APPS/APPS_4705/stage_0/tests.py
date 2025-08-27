import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('20\n') == '15800\n'
    assert solve('60\n') == '47200\n'
    print('OK')

if __name__ == '__main__':
    main()
