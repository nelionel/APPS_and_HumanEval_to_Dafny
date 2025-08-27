import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 4\n2 4 8 2 4\n8\n5\n14\n10\n') == '1\n-1\n3\n2\n'
    assert solve('3 3\n1 1 1\n1\n2\n3\n') == '1\n2\n3\n'
    assert solve('4 1\n2 4 16 32\n14\n') == '-1\n'
    assert solve('1 10\n8\n1\n2\n3\n4\n5\n6\n7\n8\n9\n16\n') == '-1\n-1\n-1\n-1\n-1\n-1\n-1\n1\n-1\n-1\n'
    assert solve('1 10\n4\n1\n2\n3\n4\n5\n6\n7\n8\n9\n16\n') == '-1\n-1\n-1\n1\n-1\n-1\n-1\n-1\n-1\n-1\n'
    assert solve('1 10\n2\n1\n2\n3\n4\n5\n6\n7\n8\n9\n16\n') == '-1\n1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n'
    assert solve('1 10\n1\n1\n2\n3\n4\n5\n6\n7\n8\n9\n16\n') == '1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n'
    print('OK')

if __name__ == '__main__':
    main()
