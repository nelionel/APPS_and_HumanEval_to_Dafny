import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '1\n'
    assert solve('3\n') == '7\n'
    assert solve('4\n') == '11\n'
    assert solve('5\n') == '71\n'
    assert solve('6\n') == '111\n'
    assert solve('9\n') == '7111\n'
    assert solve('156\n') == '111111111111111111111111111111111111111111111111111111111111111111111111111111\n'
    assert solve('255\n') == '7111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111\n'
    print('OK')

if __name__ == '__main__':
    main()
