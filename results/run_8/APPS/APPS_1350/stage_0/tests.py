import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('9 3\nACAABCCAB\n') == '6'
    assert solve('9 4\nABCABCABC\n') == '0'
    assert solve('1 26\nA\n') == '0'
    assert solve('22 1\nAAAAAAAAAAAAAAAAAAAAAA\n') == '22'
    assert solve('15 26\nWEYYDIADTLCOUEG\n') == '0'
    assert solve('2 2\nBA\n') == '2'
    assert solve('6 3\nAABBCC\n') == '6'
    assert solve('1 5\nA\n') == '0'
    assert solve('10 2\nABBBBBBBBB\n') == '2'
    assert solve('1 1\nA\n') == '1'
    assert solve('6 3\nABBCCC\n') == '3'
    assert solve('7 2\nAABBBBB\n') == '4'
    assert solve('76 26\nABCDEFGHIJKLMNOPQRSTUVWXYZABCDEFGHIJKLMNOPQRSTUVWXYABCDEFGHIJKLMNOPQRSTUVWXY\n') == '26'
    assert solve('5 3\nAABBC\n') == '3'
    assert solve('3 3\nAAC\n') == '0'
    assert solve('1 4\nD\n') == '0'
    assert solve('3 2\nBBB\n') == '0'
    assert solve('3 3\nCBA\n') == '3'
    assert solve('3 5\nABC\n') == '0'
    print('OK')

if __name__ == '__main__':
    main()
