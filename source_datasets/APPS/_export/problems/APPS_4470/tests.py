import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n1\n10\n25\n30\n14\n27\n1000000000000000000\n') == '0\n4\n6\n6\n-1\n6\n72\n'
    assert solve('1\n22876792454961\n') == '56\n'
    assert solve('1\n70745089028899904\n') == '-1\n'
    assert solve('1\n576460752303423487\n') == '-1\n'
    print('OK')

if __name__ == '__main__':
    main()
