import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '3\n'
    assert solve('11\n') == '0\n'
    assert solve('12\n') == '1\n'
    assert solve('13\n') == '1\n'
    assert solve('29\n') == '9\n'
    assert solve('30\n') == '2\n'
    assert solve('1000\n') == '3\n'
    assert solve('999\n') == '9\n'
    assert solve('100\n') == '5\n'
    assert solve('123\n') == '6\n'
    assert solve('8\n') == '8\n'
    assert solve('157\n') == '3\n'
    assert solve('289\n') == '1\n'
    assert solve('179\n') == '4\n'
    assert solve('942\n') == '0\n'
    assert solve('879\n') == '9\n'
    assert solve('394\n') == '1\n'
    assert solve('423\n') == '7\n'
    assert solve('952\n') == '3\n'
    assert solve('121\n') == '5\n'
    print('OK')

if __name__ == '__main__':
    main()
