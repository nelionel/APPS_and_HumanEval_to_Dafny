import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('a\n') == 'b\n'
    assert solve('y\n') == 'z\n'
    assert solve('c\n') == 'd\n'
    assert solve('p\n') == 'q\n'
    assert solve('d\n') == 'e\n'
    assert solve('t\n') == 'u\n'
    print('OK')

if __name__ == '__main__':
    main()
