import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['#1:', 'xxyxxy', 'xyy', '1 5 4 6 3 2']) == ['3']
    assert solve(['jphokenixr', 'joker', '2 9 3 7 8 1 6 5 4 10']) == ['5']
    print('OK')

if __name__ == '__main__':
    main()
