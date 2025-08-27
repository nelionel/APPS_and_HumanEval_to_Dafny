import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n.#.\n###\n.#.\n') == 'Yes\n'
    assert solve('5 5\n#.#.#\n.#.#.\n#.#.#\n.#.#.\n#.#.#\n') == 'No\n'
    assert solve('11 11\n...#####...\n.##.....##.\n#..##.##..#\n#..##.##..#\n#.........#\n#...###...#\n.#########.\n.#.#.#.#.#.\n##.#.#.#.##\n..##.#.##..\n.##..#..##.\n') == 'Yes\n'
    print('OK')

if __name__ == '__main__':
    main()
