import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n') == '14\n'
    assert solve('10\n') == '1110\n'
    assert solve('1\n') == '3\n'
    assert solve('3\n') == '39\n'
    assert solve('4\n') == '84\n'
    assert solve('5\n') == '155\n'
    assert solve('6\n') == '258\n'
    assert solve('7\n') == '399\n'
    assert solve('8\n') == '584\n'
    assert solve('9\n') == '819\n'
    print('OK')

if __name__ == '__main__':
    main()
