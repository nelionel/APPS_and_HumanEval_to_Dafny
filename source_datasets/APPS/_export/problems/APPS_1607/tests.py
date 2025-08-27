import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\n') == '12\n'
    assert solve('4 1\n') == '2\n'
    assert solve('1 2\n') == '2\n'
    assert solve('1 1\n') == '2\n'
    assert solve('10 15\n') == '872\n'
    assert solve('23 3\n') == '312158\n'
    assert solve('1000 2000\n') == '2\n'
    assert solve('1000 1\n') == '2\n'
    assert solve('1000 1000\n') == '987824894\n'
    assert solve('1000 500\n') == '805290096\n'
    assert solve('718 234\n') == '178750139\n'
    assert solve('1000 1999\n') == '0\n'
    assert solve('653 1305\n') == '0\n'
    assert solve('816 2\n') == '2661792\n'
    print('OK')

if __name__ == '__main__':
    main()
