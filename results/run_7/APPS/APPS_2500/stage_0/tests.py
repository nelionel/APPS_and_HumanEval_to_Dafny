import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '5\n'
    assert solve('1422\n') == '52277\n'
    assert solve('1000000000000000000\n') == '787014179\n'
    print('OK')

if __name__ == '__main__':
    main()
