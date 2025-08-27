import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('575\n') == '4\n'
    assert solve('3600\n') == '13\n'
    assert solve('999999999\n') == '26484\n'
    assert solve('1\n') == '0\n'
    assert solve('356\n') == '0\n'
    assert solve('357\n') == '1\n'
    assert solve('753\n') == '6\n'
    assert solve('3356\n') == '6\n'
    assert solve('3357\n') == '7\n'
    assert solve('7752\n') == '41\n'
    assert solve('7753\n') == '42\n'
    assert solve('57577\n') == '137\n'
    assert solve('357357\n') == '286\n'
    assert solve('5555555\n') == '1635\n'
    assert solve('37373737\n') == '3966\n'
    assert solve('333333357\n') == '8335\n'
    assert solve('500000000\n') == '14384\n'
    assert solve('777757375\n') == '26423\n'
    assert solve('777777752\n') == '26483\n'
    assert solve('777777753\n') == '26484\n'
    print('OK')

if __name__ == '__main__':
    main()
