import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n') == '3\n'
    assert solve('1 1\n') == '1\n'
    assert solve('15 11\n') == '5\n'
    assert solve('100 1\n') == '100\n'
    assert solve('100 100\n') == '1\n'
    assert solve('93 40\n') == '54\n'
    assert solve('89 21\n') == '69\n'
    assert solve('92 90\n') == '3\n'
    print('OK')

if __name__ == '__main__':
    main()
