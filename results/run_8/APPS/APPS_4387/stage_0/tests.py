import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1199\n') == 'ABC\n'
    assert solve('1200\n') == 'ARC\n'
    assert solve('4208\n') == 'AGC\n'
    assert solve('0\n') == 'ABC\n'
    assert solve('600\n') == 'ABC\n'
    assert solve('1234\n') == 'ARC\n'
    assert solve('2799\n') == 'ARC\n'
    assert solve('2800\n') == 'AGC\n'
    assert solve('3399\n') == 'AGC\n'
    print('OK')

if __name__ == '__main__':
    main()
