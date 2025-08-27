import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 3\n10 14 19 34 33\n') == '202\n'
    assert solve('9 14\n1 3 5 110 24 21 34 5 3\n') == '1837\n'
    assert solve('9 73\n67597 52981 5828 66249 75177 64141 40773 79105 16076\n') == '8128170\n'
    print('OK')

if __name__ == '__main__':
    main()
