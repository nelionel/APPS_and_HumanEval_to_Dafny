import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n6 2\n1 2') == '6 6'
    assert solve('3\n6 2 3\n1 2\n1 3') == '6 6 6'
    assert solve('1\n10') == '10'
    print('OK')

if __name__ == '__main__':
    main()
