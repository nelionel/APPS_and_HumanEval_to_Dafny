import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n') == '2\n'
    assert solve('2 2\n') == '0\n'
    assert solve('999999 999999\n') == '151840682\n'
    assert solve('1000000 1000000\n') == '0\n'
    assert solve('1 1\n') == '0\n'
    assert solve('1 2\n') == '1\n'
    assert solve('2 1\n') == '1\n'
    assert solve('163052 258005\n') == '0\n'
    assert solve('558936 210625\n') == '0\n'
    assert solve('373612 804381\n') == '0\n'
    assert solve('883017 240397\n') == '0\n'
    assert solve('49606 357486\n') == '0\n'
    assert solve('231188 115594\n') == '1\n'
    assert solve('105007 216342\n') == '0\n'
    assert solve('319297 255\n') == '0\n'
    assert solve('21179 42358\n') == '1\n'
    assert solve('803622 615354\n') == '984439211\n'
    assert solve('306868 132419\n') == '0\n'
    assert solve('691947 979659\n') == '966489110\n'
    assert solve('411938 406831\n') == '625271651\n'
    print('OK')

if __name__ == '__main__':
    main()
