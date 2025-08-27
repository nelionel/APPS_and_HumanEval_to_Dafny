import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n95831\n100120013\n252525252525\n') == '3\n5\n0\n'
    assert solve('1\n1111\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
