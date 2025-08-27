import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n00\n01\n111\n110\n') == '00\n0101\n111\n101010\n'
    assert solve('1\n0001010000\n') == '01010101010101010101\n'
    assert solve('5\n0\n1\n00\n01\n10\n') == '0\n1\n00\n0101\n1010\n'
    print('OK')

if __name__ == '__main__':
    main()
