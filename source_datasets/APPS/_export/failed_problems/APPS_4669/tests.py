import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\nhacker book\n') == '4\n'
    assert solve('3\nprogramming is awesome\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
