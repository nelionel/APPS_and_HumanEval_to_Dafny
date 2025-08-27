import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 900\n') == 'Yes\n'
    assert solve('1 501\n') == 'No\n'
    assert solve('4 2000\n') == 'Yes\n'
    assert solve('100 100000\n') == 'No\n'
    assert solve('1 500\n') == 'Yes\n'
    assert solve('84 42001\n') == 'No\n'
    assert solve('13 6498\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
