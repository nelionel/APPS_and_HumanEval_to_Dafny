import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('rng gorilla apple\n') == 'YES\n'
    assert solve('yakiniku unagi sushi\n') == 'NO\n'
    assert solve('a a a\n') == 'YES\n'
    assert solve('aaaaaaaaab aaaaaaaaaa aaaaaaaaab\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
