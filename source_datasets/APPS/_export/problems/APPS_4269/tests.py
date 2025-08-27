import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3776\n') == 'Bad\n'
    assert solve('8080\n') == 'Good\n'
    assert solve('1333\n') == 'Bad\n'
    assert solve('0024\n') == 'Bad\n'
    assert solve('0930\n') == 'Good\n'
    assert solve('3355\n') == 'Bad\n'
    assert solve('6700\n') == 'Bad\n'
    assert solve('0000\n') == 'Bad\n'
    assert solve('1111\n') == 'Bad\n'
    assert solve('8901\n') == 'Good\n'
    assert solve('3695\n') == 'Good\n'
    assert solve('1119\n') == 'Bad\n'
    assert solve('4649\n') == 'Good\n'
    print('OK')

if __name__ == '__main__':
    main()
