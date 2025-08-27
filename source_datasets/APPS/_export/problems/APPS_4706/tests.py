import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('ant\nobe\nrec\n') == 'abc\n'
    assert solve('edu\ncat\nion\n') == 'ean\n'
    print('OK')

if __name__ == '__main__':
    main()
