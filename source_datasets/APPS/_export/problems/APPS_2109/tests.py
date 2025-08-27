import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n-1 2 0\n') == '1 -1\n1 2\n1 0\n'
    assert solve('4\n-1 -2 -3 0\n') == '1 -1\n2 -3 -2\n1 0\n'
    assert solve('5\n-1 -2 1 2 0\n') == '1 -1\n2 1 2\n2 0 -2\n'
    assert solve('5\n-1 -2 -3 -4 0\n') == '1 -1\n2 -4 -3\n2 0 -2\n'
    assert solve('3\n-101 101 0\n') == '1 -101\n1 101\n1 0\n'
    assert solve('21\n-100 -200 -300 -400 -500 -600 -700 -800 -900 -1000 0 100 200 300 400 500 600 700 800 900 1000\n') == '9 -100 -200 -300 -400 -500 -600 -700 -800 -900\n10 100 200 300 400 500 600 700 800 900 1000\n2 0 -1000\n'
    assert solve('4\n0 -1 -2 -3\n') == '1 -1\n2 -3 -2\n1 0\n'
    print('OK')

if __name__ == '__main__':
    main()
