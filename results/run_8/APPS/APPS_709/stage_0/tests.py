import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n') == '2\n'
    assert solve('8\n') == '1\n'
    assert solve('536870911\n') == '29\n'
    assert solve('1\n') == '1\n'
    assert solve('343000816\n') == '14\n'
    assert solve('559980448\n') == '12\n'
    assert solve('697681824\n') == '14\n'
    assert solve('41313494\n') == '14\n'
    assert solve('673935585\n') == '13\n'
    assert solve('117422204\n') == '19\n'
    assert solve('954746654\n') == '15\n'
    assert solve('536838144\n') == '14\n'
    assert solve('1000000000\n') == '13\n'
    assert solve('2\n') == '1\n'
    assert solve('3\n') == '2\n'
    assert solve('4\n') == '1\n'
    assert solve('6\n') == '2\n'
    assert solve('7\n') == '3\n'
    assert solve('9\n') == '2\n'
    assert solve('10\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
