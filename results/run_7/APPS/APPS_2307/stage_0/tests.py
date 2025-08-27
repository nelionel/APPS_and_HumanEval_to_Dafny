import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['1', '1', '', '']) == ['NOT READY']
    assert solve(['1', '2', '', '']) == ['READY FOR BATTLE']
    assert solve(['4', '11 12 13 14', '', '']) == ['NOT READY']
    assert solve(['3', '2 3 4', '', '']) == ['READY FOR BATTLE']
    assert solve(['5', '1 2 3 4 5', '', '']) == ['NOT READY']
    print('OK')

if __name__ == '__main__':
    main()
