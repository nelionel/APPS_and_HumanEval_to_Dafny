import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 1\n') == '2 3\n'
    assert solve('7 3\n') == '1 6\n2 5\n3 4\n'
    assert solve('3 1\n') == ''
    assert solve('5 2\n') == '5 2\n'
    assert solve('9 4\n') == '9 4\n'
    assert solve('11 5\n') == '11 5\n'
    assert solve('146037 73018\n') == '146037 73018\n'
    assert solve('179651 89825\n') == '179651 89825\n'
    assert solve('13265 6632\n') == '13265 6632\n'
    assert solve('46879 23439\n') == '46879 23439\n'
    assert solve('80493 40246\n') == '80493 40246\n'
    assert solve('8383 2466\n') == '8383 2466\n'
    assert solve('25190 4535\n') == '25190 4535\n'
    assert solve('41997 7219\n') == '41997 7219\n'
    assert solve('58804 1294\n') == '58804 1294\n'
    assert solve('75611 32437\n') == '75611 32437\n'
    assert solve('9 3\n') == '9 3\n'
    assert solve('6 1\n') == '6 1\n'
    assert solve('3 1\n') == '3 1\n'
    assert solve('10 2\n') == '10 2\n'
    print('OK')

if __name__ == '__main__':
    main()
