import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2017/01/07\n') == '2018/01/07\n'
    assert solve('2017/01/31\n') == '2018/01/31\n'
    print('OK')

if __name__ == '__main__':
    main()
