import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('QWERTYASDFZXCV\n') == '5\n'
    assert solve('ZABCZ\n') == '4\n'
    assert solve('HASFJGHOGAKZZFEGA\n') == '12\n'
    print('OK')

if __name__ == '__main__':
    main()
