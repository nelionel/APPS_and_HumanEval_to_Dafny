import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 2\n') == '2\n'
    assert solve('5 3\n') == '-1\n'
    assert solve('12 5\n') == '6\n'
    assert solve('1 1\n') == '1\n'
    assert solve('866421317361600 26880\n') == '866421317361600\n'
    assert solve('866421317361600 26881\n') == '-1\n'
    assert solve('1000000000000000 1000000000\n') == '-1\n'
    assert solve('1000000000000000 100\n') == '1953125\n'
    assert solve('1 2\n') == '-1\n'
    assert solve('4 3\n') == '4\n'
    assert solve('4 4\n') == '-1\n'
    assert solve('9 3\n') == '9\n'
    assert solve('21 3\n') == '7\n'
    assert solve('67280421310721 1\n') == '1\n'
    assert solve('6 3\n') == '3\n'
    assert solve('3 3\n') == '-1\n'
    assert solve('16 3\n') == '4\n'
    assert solve('1 1000\n') == '-1\n'
    assert solve('16 4\n') == '8\n'
    assert solve('36 8\n') == '18\n'
    print('OK')

if __name__ == '__main__':
    main()
