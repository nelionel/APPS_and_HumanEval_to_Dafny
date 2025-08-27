import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('10\n') == '10\n'
    assert solve('12\n') == '6\n'
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '2\n'
    assert solve('4\n') == '2\n'
    assert solve('8\n') == '2\n'
    assert solve('3\n') == '3\n'
    assert solve('31\n') == '31\n'
    assert solve('97\n') == '97\n'
    assert solve('1000000000000\n') == '10\n'
    assert solve('15\n') == '15\n'
    assert solve('894\n') == '894\n'
    assert solve('271\n') == '271\n'
    assert solve('2457\n') == '273\n'
    assert solve('2829\n') == '2829\n'
    assert solve('5000\n') == '10\n'
    assert solve('20\n') == '10\n'
    assert solve('68\n') == '34\n'
    assert solve('3096\n') == '258\n'
    assert solve('1024\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
