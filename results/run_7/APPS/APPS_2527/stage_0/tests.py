import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['iloveyou']) == ['happy']
    assert solve(['ulrvysioqjifo']) == ['sad']
    assert solve(['abcvleouioydef']) == ['happy']
    print('OK')

if __name__ == '__main__':
    main()
