import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('20\n') == '10 2'
    assert solve('5184\n') == '6 4'
    assert solve('1000000\n') == '10 4'
    assert solve('999979\n') == '999979 0'
    assert solve('559872\n') == '6 4'
    assert solve('256\n') == '2 3'
    assert solve('279936\n') == '6 4'
    assert solve('1\n') == '1 0\n'
    assert solve('786432\n') == '6 6'
    assert solve('531441\n') == '3 5'
    assert solve('524288\n') == '2 6'
    assert solve('605000\n') == '110 3'
    assert solve('328509\n') == '69 3'
    assert solve('9602\n') == '9602 0'
    assert solve('196608\n') == '6 5'
    assert solve('982081\n') == '991 1'
    assert solve('999983\n') == '999983 0'
    assert solve('30492\n') == '462 2'
    assert solve('262144\n') == '2 6'
    assert solve('390625\n') == '5 3'
    print('OK')

if __name__ == '__main__':
    main()
