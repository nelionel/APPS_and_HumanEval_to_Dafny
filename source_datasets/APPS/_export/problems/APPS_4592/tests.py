import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '4\n'
    assert solve('6\n') == '30\n'
    assert solve('1000\n') == '972926972\n'
    print('OK')

if __name__ == '__main__':
    main()
