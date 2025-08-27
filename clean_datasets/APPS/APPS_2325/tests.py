import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n6 3\n4 2\n') == '36\n6\n'
    assert solve('1\n524288 1000000\n') == '645043186\n'
    assert solve('1\n65536 1000000\n') == '928522471\n'
    assert solve('1\n5612 11399\n') == '215664246\n'
    print('OK')

if __name__ == '__main__':
    main()
