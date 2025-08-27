import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '1'
    assert solve('5\n') == '70'
    assert solve('2\n') == '2'
    assert solve('3\n') == '6'
    assert solve('4\n') == '20'
    assert solve('6\n') == '252'
    assert solve('7\n') == '924'
    assert solve('9\n') == '12870'
    assert solve('10\n') == '48620'
    assert solve('8\n') == '3432'
    print('OK')

if __name__ == '__main__':
    main()
