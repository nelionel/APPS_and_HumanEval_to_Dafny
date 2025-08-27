import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abaababaab\n') == '6\n'
    assert solve('xxxx\n') == '2\n'
    assert solve('abcabcabcabc\n') == '6\n'
    assert solve('akasakaakasakasakaakas\n') == '14\n'
    print('OK')

if __name__ == '__main__':
    main()
