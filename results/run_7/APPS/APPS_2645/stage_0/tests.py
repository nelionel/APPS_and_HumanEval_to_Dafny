import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('gpg\n') == '0\n'
    assert solve('ggppgggpgg\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
