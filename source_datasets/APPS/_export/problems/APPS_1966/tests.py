import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n0\n\n0\n\n1\n\n0\n') == '1\n'
    assert solve('3\n101\n010\n101\n\n101\n000\n101\n\n010\n101\n011\n\n010\n101\n010\n') == '2\n'
    assert solve('3\n000\n000\n000\n\n111\n111\n111\n\n111\n111\n111\n\n000\n000\n000\n') == '16\n'
    assert solve('3\n101\n010\n101\n\n101\n010\n101\n\n101\n010\n101\n\n101\n010\n101\n') == '18\n'
    assert solve('1\n1\n\n0\n\n1\n\n0\n') == '0\n'
    assert solve('1\n0\n\n0\n\n1\n\n1\n') == '0\n'
    assert solve('1\n1\n\n1\n\n0\n\n1\n') == '1\n'
    assert solve('1\n0\n\n0\n\n0\n\n0\n') == '2\n'
    assert solve('1\n1\n\n1\n\n0\n\n0\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
