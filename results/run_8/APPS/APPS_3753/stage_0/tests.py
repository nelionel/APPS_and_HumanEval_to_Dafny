import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\n..\n..\n') == '2\n'
    assert solve('4 4\n....\n#.#.\n....\n.#..\n') == '1\n'
    assert solve('3 4\n....\n.##.\n....\n') == '2\n'
    assert solve('1 5\n.....\n') == '1\n'
    assert solve('5 1\n.\n.\n.\n.\n.\n') == '1\n'
    assert solve('1 3\n.#.\n') == '0\n'
    assert solve('6 1\n.\n.\n#\n.\n.\n.\n') == '0\n'
    assert solve('5 2\n..\n..\n..\n..\n#.\n') == '1\n'
    assert solve('4 3\n..#\n...\n..#\n#..\n') == '1\n'
    assert solve('5 4\n...#\n....\n....\n###.\n....\n') == '1\n'
    assert solve('4 2\n..\n#.\n..\n..\n') == '1\n'
    assert solve('5 4\n....\n.##.\n...#\n....\n....\n') == '1\n'
    assert solve('5 4\n....\n....\n#...\n.##.\n....\n') == '1\n'
    assert solve('4 5\n.....\n.....\n.....\n.....\n') == '2\n'
    assert solve('6 3\n...\n..#\n..#\n...\n#.#\n#..\n') == '1\n'
    assert solve('4 5\n.....\n.....\n...#.\n..#..\n') == '1\n'
    assert solve('2 3\n...\n.#.\n') == '1\n'
    assert solve('2 2\n.#\n..\n') == '1\n'
    assert solve('5 4\n....\n....\n....\n....\n....\n') == '2\n'
    assert solve('3 6\n......\n......\n......\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
