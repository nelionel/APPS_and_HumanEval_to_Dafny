import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4 6\n#..#..\n.....#\n....#.\n#.#...\n') == '8\n'
    assert solve('8 8\n..#...#.\n....#...\n##......\n..###..#\n...#..#.\n##....#.\n#...#...\n###.#..#\n') == '13\n'
    print('OK')

if __name__ == '__main__':
    main()
