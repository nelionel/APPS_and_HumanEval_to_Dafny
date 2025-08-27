import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 11\n4 2\n191 31415926\n') == '1\n0\n1337\n'
    assert solve('1\n8585 99\n') == '17170\n'
    assert solve('1\n9 9009\n') == '27\n'
    assert solve('1\n8585 8976\n') == '25755\n'
    assert solve('1\n1 99999\n') == '5\n'
    assert solve('1\n12112004 98798745\n') == '84784028\n'
    print('OK')

if __name__ == '__main__':
    main()
