import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n1 999\n999 1\n') == 'AG\n'
    assert solve('3\n400 600\n400 600\n400 600\n') == 'AGA\n'
    assert solve('2\n500 500\n500 500\n') == 'AG\n'
    assert solve('1\n1 999\n') == 'A\n'
    assert solve('10\n1 999\n1 999\n1 999\n1 999\n1 999\n1 999\n1 999\n1 999\n1 999\n1 999\n') == 'AAAAAAAAAA\n'
    assert solve('2\n499 501\n501 499\n') == 'AG\n'
    assert solve('3\n500 500\n1 999\n400 600\n') == 'AGA\n'
    assert solve('1\n0 1000\n') == 'A\n'
    assert solve('1\n500 500\n') == 'A\n'
    assert solve('1\n1000 0\n') == 'G\n'
    print('OK')

if __name__ == '__main__':
    main()
