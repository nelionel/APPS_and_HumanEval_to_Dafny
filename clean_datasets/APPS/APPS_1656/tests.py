import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('vvvovvv\n') == '4\n'
    assert solve('vvovooovovvovoovoovvvvovovvvov\n') == '100\n'
    assert solve('v\n') == '0\n'
    assert solve('vvovv\n') == '1\n'
    assert solve('vo\n') == '0\n'
    assert solve('vvoovv\n') == '2\n'
    assert solve('vvovvovvovvovv\n') == '20\n'
    assert solve('ovvo\n') == '0\n'
    assert solve('vovvv\n') == '0\n'
    assert solve('voovovvvoo\n') == '0\n'
    assert solve('vovoovovvoovvvvvvovo\n') == '10\n'
    assert solve('ovvvvovovvvvovoovovovovvvvvvvoovoovvovvoooooovo\n') == '463\n'
    assert solve('o\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
