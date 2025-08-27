import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1 3 0\nAB\nAC\n') == 'Yes\nA\nC\n'
    assert solve('3 1 0 0\nAB\nBC\nAB\n') == 'No\n'
    assert solve('1 0 9 0\nAC\n') == 'No\n'
    assert solve('8 6 9 1\nAC\nBC\nAB\nBC\nAC\nBC\nAB\nAB\n') == 'Yes\nC\nB\nB\nC\nC\nB\nA\nA\n'
    print('OK')

if __name__ == '__main__':
    main()
