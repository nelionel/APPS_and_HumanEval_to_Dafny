import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('121\n') == '6\n'
    assert solve('10\n') == '3\n'
    assert solve('72\n') == '15\n'
    assert solve('1\n') == '1\n'
    assert solve('2\n') == '2\n'
    assert solve('3\n') == '3\n'
    assert solve('4\n') == '4\n'
    assert solve('5\n') == '5\n'
    assert solve('6\n') == '6\n'
    assert solve('7\n') == '6\n'
    assert solve('11\n') == '2\n'
    assert solve('12\n') == '3\n'
    assert solve('2038946593\n') == '145\n'
    assert solve('81924761239462\n') == '321\n'
    assert solve('973546235465729\n') == '263\n'
    assert solve('999999999999999\n') == '32\n'
    assert solve('21\n') == '5\n'
    assert solve('79\n') == '10\n'
    assert solve('33\n') == '6\n'
    assert solve('185\n') == '16\n'
    print('OK')

if __name__ == '__main__':
    main()
