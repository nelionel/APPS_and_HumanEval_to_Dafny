import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('?tc????\ncoder\n') == 'atcoder\n'
    assert solve('??p??d??\nabc\n') == 'UNRESTORABLE\n'
    print('OK')

if __name__ == '__main__':
    main()
