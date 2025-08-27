import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n') == '2\n'
    assert solve('5\n') == '2\n'
    assert solve('10\n') == '4\n'
    assert solve('55\n') == '10\n'
    assert solve('56\n') == '1\n'
    assert solve('1000000000000\n') == '88209\n'
    assert solve('847194127849\n') == '255708\n'
    assert solve('294719472984\n') == '593358\n'
    assert solve('999999911791\n') == '1414213\n'
    assert solve('999999911792\n') == '1\n'
    assert solve('100000000000000\n') == '1749820\n'
    assert solve('1\n') == '1\n'
    assert solve('99993\n') == '312\n'
    assert solve('99994\n') == '313\n'
    assert solve('99995\n') == '314\n'
    assert solve('99990\n') == '309\n'
    assert solve('2\n') == '1\n'
    assert solve('99991\n') == '310\n'
    assert solve('99992\n') == '311\n'
    assert solve('99996\n') == '315\n'
    print('OK')

if __name__ == '__main__':
    main()
