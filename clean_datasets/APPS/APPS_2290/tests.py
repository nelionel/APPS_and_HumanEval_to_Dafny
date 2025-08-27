import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('14 8\n1 2\n2 7\n3 4\n6 3\n5 7\n3 8\n6 8\n11 12\n') == '1\n'
    assert solve('200000 3\n7 9\n9 8\n4 5\n') == '0\n'
    assert solve('3 1\n1 3\n') == '1\n'
    assert solve('200000 1\n1 200000\n') == '199998\n'
    assert solve('500 5\n100 300\n200 400\n420 440\n430 450\n435 460\n') == '335\n'
    print('OK')

if __name__ == '__main__':
    main()
