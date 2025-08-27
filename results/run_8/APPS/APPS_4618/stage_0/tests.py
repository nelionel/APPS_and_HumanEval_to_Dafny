import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aba\n4\n') == 'b\n'
    assert solve('atcoderandatcodeer\n5\n') == 'andat\n'
    assert solve('z\n1\n') == 'z\n'
    print('OK')

if __name__ == '__main__':
    main()
