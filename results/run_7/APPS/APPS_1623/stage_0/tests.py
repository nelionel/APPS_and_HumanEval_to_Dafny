import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2 2\n') == '5 7\n'
    assert solve('5 1 5\n') == '5 31\n'
    assert solve('106 16 18\n') == '65625 11796479\n'
    assert solve('114 18 19\n') == '262239 25427967\n'
    assert solve('655 3 18\n') == '659 83755007\n'
    assert solve('1000 1 20\n') == '1000 514850815\n'
    assert solve('1000 20 20\n') == '1049555 514850815\n'
    assert solve('1 1 1\n') == '1 1\n'
    assert solve('588 13 15\n') == '8766 9420799\n'
    assert solve('408 13 13\n') == '8586 1626111\n'
    assert solve('879 17 17\n') == '131933 56623103\n'
    assert solve('17 2 14\n') == '18 40959\n'
    assert solve('624 7 17\n') == '744 39911423\n'
    assert solve('1000 1 1\n') == '1000 1000\n'
    print('OK')

if __name__ == '__main__':
    main()
