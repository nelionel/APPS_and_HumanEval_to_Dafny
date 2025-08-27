import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1\n') == 'Brown\n'
    assert solve('5 0\n') == 'Alice\n'
    assert solve('0 0\n') == 'Brown\n'
    assert solve('4 8\n') == 'Alice\n'
    print('OK')

if __name__ == '__main__':
    main()
