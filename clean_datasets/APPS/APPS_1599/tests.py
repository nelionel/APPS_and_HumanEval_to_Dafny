import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('......\n4\n3 4\n2 3\n1 6\n2 6\n') == '1\n1\n5\n4\n'
    assert solve('#..###\n5\n1 3\n5 6\n1 5\n3 6\n3 4\n') == '1\n1\n2\n2\n0\n'
    assert solve('.#...#..\n6\n1 5\n2 3\n6 7\n2 4\n2 5\n1 3\n') == '2\n0\n0\n1\n2\n0\n'
    assert solve('#.#.#..\n5\n3 4\n4 5\n5 7\n5 7\n1 3\n') == '0\n0\n1\n1\n0\n'
    assert solve('#.##.##.\n7\n1 8\n2 6\n2 6\n6 8\n3 5\n2 4\n2 5\n') == '2\n1\n1\n1\n1\n1\n1\n'
    assert solve('#..#\n1\n1 4\n') == '1\n'
    assert solve('#..##...#.\n7\n5 9\n6 10\n1 7\n5 8\n3 5\n2 10\n3 4\n') == '2\n2\n3\n2\n1\n4\n0\n'
    assert solve('#.#.#\n7\n1 2\n3 4\n3 5\n2 3\n3 5\n1 5\n1 3\n') == '0\n0\n0\n0\n0\n0\n0\n'
    assert solve('###..#...#\n2\n2 4\n1 2\n') == '1\n1\n'
    assert solve('..\n1\n1 2\n') == '1\n'
    assert solve('##\n1\n1 2\n') == '1\n'
    assert solve('.#\n1\n1 2\n') == '0\n'
    assert solve('#.\n1\n1 2\n') == '0\n'
    assert solve('...\n2\n1 2\n1 2\n') == '1\n1\n'
    print('OK')

if __name__ == '__main__':
    main()
