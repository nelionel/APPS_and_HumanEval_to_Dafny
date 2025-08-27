import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 3\n') == '6\n'
    assert solve('2 2\n') == '14\n'
    assert solve('3 3\n') == '174\n'
    assert solve('1 1000000\n') == '2000000\n'
    assert solve('1000000 1\n') == '1000001\n'
    assert solve('500 500\n') == '383255233\n'
    assert solve('1000000 1000000\n') == '247171672\n'
    print('OK')

if __name__ == '__main__':
    main()
