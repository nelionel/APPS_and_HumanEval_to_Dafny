import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('|[a:b:|]\n') == '4\n'
    assert solve('|]:[|:]\n') == '-1\n'
    assert solve(':][:\n') == '-1\n'
    assert solve(':[]:\n') == '-1\n'
    assert solve('[[:]]\n') == '-1\n'
    assert solve('[::]\n') == '4\n'
    assert solve(']:|:[\n') == '-1\n'
    assert solve(':::::]\n') == '-1\n'
    assert solve('::::]\n') == '-1\n'
    assert solve('::[]\n') == '-1\n'
    assert solve('[]\n') == '-1\n'
    assert solve('[a|[::]\n') == '4\n'
    assert solve('dsfdsfds\n') == '-1\n'
    assert solve(':[||]:\n') == '-1\n'
    assert solve('::]\n') == '-1\n'
    assert solve(':::]\n') == '-1\n'
    assert solve('[||]\n') == '-1\n'
    assert solve(':[[[:]]]:\n') == '-1\n'
    assert solve('::]::[:]::[::\n') == '-1\n'
    assert solve('[:|:]\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
