import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n8 12 40\n') == '2\n'
    assert solve('4\n5 6 8 10\n') == '0\n'
    assert solve('6\n382253568 723152896 37802240 379425024 404894720 471526144\n') == '8\n'
    print('OK')

if __name__ == '__main__':
    main()
