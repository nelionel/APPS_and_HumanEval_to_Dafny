import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('xyz\nabc\n') == 'xaybzc\n'
    assert solve('atcoderbeginnercontest\natcoderregularcontest\n') == 'aattccooddeerrbreeggiunlnaerrccoonntteesstt\n'
    print('OK')

if __name__ == '__main__':
    main()
