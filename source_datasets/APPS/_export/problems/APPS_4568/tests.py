import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\naabbca\n') == '2\n'
    assert solve('10\naaaaaaaaaa\n') == '1\n'
    assert solve('45\ntgxgdqkyjzhyputjjtllptdfxocrylqfqjynmfbfucbir\n') == '9\n'
    print('OK')

if __name__ == '__main__':
    main()
