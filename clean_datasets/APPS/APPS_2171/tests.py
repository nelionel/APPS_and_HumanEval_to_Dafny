import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve(['0']) == ['yes']
    assert solve(['1']) == ['yes']
    assert solve(['2']) == ['no']
    assert solve(['3']) == ['yes']
    assert solve(['6']) == ['yes']
    assert solve(['7']) == ['yes']
    assert solve(['10']) == ['no']
    print('OK')

if __name__ == '__main__':
    main()
