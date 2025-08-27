import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 -1 -1\n') == '499122179\n'
    assert solve('2\n1 2\n') == '0\n'
    assert solve('2\n-1 -1\n') == '499122177\n'
    assert solve('5\n-1 -1 5 -1 1\n') == '499122183\n'
    assert solve('1\n1\n') == '0\n'
    assert solve('1\n-1\n') == '0\n'
    assert solve('4\n-1 -1 -1 -1\n') == '3\n'
    assert solve('4\n3 1 4 2\n') == '3\n'
    assert solve('69\n-1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1 -1\n') == '1173\n'
    print('OK')

if __name__ == '__main__':
    main()
