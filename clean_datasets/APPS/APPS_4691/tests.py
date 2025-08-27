import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\nAC\nTLE\nAC\nAC\nWA\nTLE\n') == 'AC x 3\nWA x 1\nTLE x 2\nRE x 0\n'
    assert solve('10\nAC\nAC\nAC\nAC\nAC\nAC\nAC\nAC\nAC\nAC\n') == 'AC x 10\nWA x 0\nTLE x 0\nRE x 0\n'
    print('OK')

if __name__ == '__main__':
    main()
