import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3\nabc\narc\n') == '#####\n#abc#\n#arc#\n#####\n'
    assert solve('1 1\nz\n') == '###\n#z#\n###\n'
    print('OK')

if __name__ == '__main__':
    main()
