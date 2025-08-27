import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('60\n') == '1\n'
    assert solve('-60\n') == '3\n'
    assert solve('0\n') == '0\n'
    assert solve('44\n') == '0\n'
    assert solve('45\n') == '0\n'
    assert solve('46\n') == '1\n'
    assert solve('134\n') == '1\n'
    assert solve('135\n') == '1\n'
    assert solve('136\n') == '2\n'
    assert solve('224\n') == '2\n'
    assert solve('225\n') == '2\n'
    assert solve('226\n') == '3\n'
    assert solve('227\n') == '3\n'
    assert solve('313\n') == '3\n'
    assert solve('314\n') == '3\n'
    assert solve('315\n') == '0\n'
    assert solve('316\n') == '0\n'
    assert solve('358\n') == '0\n'
    assert solve('359\n') == '0\n'
    assert solve('360\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
