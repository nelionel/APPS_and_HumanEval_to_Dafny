import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('abba\n') == '6 1 0 0 \n'
    assert solve('abacaba\n') == '12 4 1 0 0 0 0 \n'
    assert solve('qqqpvmgd\n') == '11 3 0 0 0 0 0 0 \n'
    assert solve('wyemcafatp\n') == '11 1 0 0 0 0 0 0 0 0 \n'
    print('OK')

if __name__ == '__main__':
    main()
