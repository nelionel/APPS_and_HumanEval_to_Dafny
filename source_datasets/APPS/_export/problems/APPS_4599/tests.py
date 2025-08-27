import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n3 1\n') == '2\n'
    assert solve('3\n2 7 4\n') == '5\n'
    assert solve('4\n20 18 2 18\n') == '18\n'
    print('OK')

if __name__ == '__main__':
    main()
