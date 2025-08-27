import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('atcoder\n') == 'acdr\n'
    assert solve('aaaa\n') == 'aa\n'
    assert solve('z\n') == 'z\n'
    assert solve('fukuokayamaguchi\n') == 'fkoaaauh\n'
    print('OK')

if __name__ == '__main__':
    main()
