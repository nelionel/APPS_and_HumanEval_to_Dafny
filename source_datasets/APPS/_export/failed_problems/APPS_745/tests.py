import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n') == '6\n'
    assert solve('3 3\n') == '0\n'
    assert solve('4 0\n') == '24\n'
    assert solve('1337 42\n') == '807905441\n'
    assert solve('1 0\n') == '1\n'
    assert solve('2 0\n') == '2\n'
    assert solve('2 1\n') == '4\n'
    assert solve('3 0\n') == '6\n'
    assert solve('3 1\n') == '36\n'
    assert solve('4 1\n') == '288\n'
    assert solve('4 2\n') == '168\n'
    assert solve('4 3\n') == '8\n'
    assert solve('4 4\n') == '0\n'
    assert solve('4 5\n') == '0\n'
    assert solve('4 6\n') == '0\n'
    assert solve('3000 0\n') == '201761277\n'
    assert solve('3000 42\n') == '281860640\n'
    assert solve('3000 1337\n') == '729468301\n'
    assert solve('3000 3713\n') == '0\n'
    assert solve('3000 2999\n') == '6000\n'
    print('OK')

if __name__ == '__main__':
    main()
