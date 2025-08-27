import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n2 69\n68 70\n6 4\n4 4 4 4 4 4\n9 38\n-21 83 50 -59 -77 15 -71 -78 20\n') == '1\n0\n2\n'
    assert solve('1\n4 4\n3 6 6 2\n') == '2\n'
    assert solve('1\n4 4\n3 3 5 6\n') == '2\n'
    assert solve('1\n3 3\n4 2 3\n') == '1\n'
    assert solve('1\n3 4\n5 5 5\n') == '2\n'
    assert solve('1\n4 2\n1 1 3 4\n') == '2\n'
    assert solve('1\n2 2\n0 5\n') == '2\n'
    assert solve('1\n2 1\n-10 13\n') == '2\n'
    assert solve('7\n2 7\n7 1313\n2 8\n8 1211\n2 9\n12 121\n2 121\n121 312\n2 121\n312 121\n2 7\n1313 7\n2 8\n1211 8\n') == '1\n1\n2\n1\n1\n1\n1\n'
    print('OK')

if __name__ == '__main__':
    main()
