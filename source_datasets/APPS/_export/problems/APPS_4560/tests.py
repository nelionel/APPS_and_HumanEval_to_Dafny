import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2018\n218\n') == 'Yes\n'
    assert solve('2763\n0\n') == 'No\n'
    assert solve('37\n514\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
