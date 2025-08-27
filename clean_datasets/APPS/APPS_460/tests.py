import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('239 10880 9889\n') == '0\n'
    assert solve('26 7258 6123\n') == '2\n'
    assert solve('493 8000 8000\n') == '24\n'
    assert solve('101 6800 6500\n') == '0\n'
    assert solve('329 19913 19900\n') == '8\n'
    assert solve('264 19252 10888\n') == '0\n'
    assert solve('176 9670 9174\n') == '6\n'
    assert solve('42 11 6\n') == '27\n'
    assert solve('412 17647 15917\n') == '8\n'
    assert solve('91 4883 4302\n') == '12\n'
    assert solve('200 16031 15842\n') == '24\n'
    assert solve('186 18666 18329\n') == '23\n'
    assert solve('486 9748 9598\n') == '25\n'
    assert solve('180 4213 4207\n') == '27\n'
    assert solve('329 19989 1\n') == '0\n'
    assert solve('390 11676 2570\n') == '0\n'
    assert solve('173 7017 4512\n') == '0\n'
    assert solve('38 6404 5034\n') == '0\n'
    assert solve('364 17243 16625\n') == '0\n'
    assert solve('57 11066 9738\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
