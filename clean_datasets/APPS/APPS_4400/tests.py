import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('RRS\n') == '2\n'
    assert solve('SSS\n') == '0\n'
    assert solve('RSR\n') == '1\n'
    assert solve('SRS\n') == '1\n'
    assert solve('SSR\n') == '1\n'
    assert solve('RRR\n') == '3\n'
    assert solve('RSS\n') == '1\n'
    assert solve('SRR\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
