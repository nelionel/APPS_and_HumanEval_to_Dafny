import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 4\n1 1\n4 4\n..#.\n..#.\n.#..\n.#..\n') == '1\n'
    assert solve('4 4\n1 4\n4 1\n.##.\n####\n####\n.##.\n') == '-1\n'
    assert solve('4 4\n2 2\n3 3\n....\n....\n....\n....\n') == '0\n'
    assert solve('4 5\n1 2\n2 5\n#.###\n####.\n#..##\n#..##\n') == '2\n'
    print('OK')

if __name__ == '__main__':
    main()
