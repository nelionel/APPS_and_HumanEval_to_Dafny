import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 5\n.....\n.#.#.\n.....\n') == '11211\n1#2#1\n11211\n'
    assert solve('3 5\n#####\n#####\n#####\n') == '#####\n#####\n#####\n'
    assert solve('6 6\n#####.\n#.#.##\n####.#\n.#..#.\n#.##..\n#.#...\n') == '#####3\n#8#7##\n####5#\n4#65#2\n#5##21\n#4#310\n'
    print('OK')

if __name__ == '__main__':
    main()
