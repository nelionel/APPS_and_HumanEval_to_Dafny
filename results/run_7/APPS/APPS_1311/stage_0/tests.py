import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n2 3\n3 1\n6 1\n0 2\n') == '3\n'
    assert solve('1\n42 23\n') == '1\n'
    assert solve('2\n1 5\n2 6\n') == '1\n'
    assert solve('2\n1 5\n12 6\n') == '2\n'
    assert solve('1\n0 1\n') == '1\n'
    assert solve('1\n1000000000 1000000000\n') == '1\n'
    assert solve('2\n4 4\n12 5\n') == '1\n'
    assert solve('2\n4 4\n12 4\n') == '2\n'
    assert solve('2\n4 4\n12 3\n') == '2\n'
    assert solve('3\n0 1\n2 1\n4 1\n') == '3\n'
    assert solve('3\n0 1\n2 2\n4 1\n') == '2\n'
    assert solve('2\n0 1\n1000000000 1\n') == '2\n'
    assert solve('2\n0 1000000000\n1000000000 1000000000\n') == '1\n'
    assert solve('1\n76438 10\n') == '1\n'
    assert solve('10\n6 15\n4 5\n1 4\n2 4\n0 6\n9 5\n8 14\n5 4\n7 20\n10 20\n') == '1\n'
    assert solve('10\n0 3\n30 3\n54 3\n6 3\n36 3\n12 3\n42 3\n24 3\n48 3\n18 3\n') == '10\n'
    assert solve('10\n48 4\n54 4\n12 4\n6 4\n30 4\n36 4\n24 4\n0 4\n42 4\n18 4\n') == '5\n'
    assert solve('11\n0 4\n54 4\n48 4\n18 4\n24 4\n42 4\n6 4\n36 4\n12 4\n30 4\n60 4\n') == '6\n'
    assert solve('12\n66 4\n12 4\n60 4\n24 4\n48 4\n0 4\n36 4\n30 4\n6 4\n54 4\n42 4\n18 4\n') == '6\n'
    assert solve('1\n0 1000000000\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
