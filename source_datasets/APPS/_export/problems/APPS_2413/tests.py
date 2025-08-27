import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n5\n00100\n8\n00000000\n5\n11111\n3\n110\n') == '6\n8\n10\n6\n'
    assert solve('14\n1\n0\n1\n1\n2\n00\n2\n01\n2\n10\n2\n11\n3\n000\n3\n001\n3\n010\n3\n011\n3\n100\n3\n101\n3\n110\n3\n111\n') == '1\n2\n2\n4\n4\n4\n3\n6\n4\n6\n6\n6\n6\n6\n'
    assert solve('1\n100\n0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000\n') == '100\n'
    print('OK')

if __name__ == '__main__':
    main()
