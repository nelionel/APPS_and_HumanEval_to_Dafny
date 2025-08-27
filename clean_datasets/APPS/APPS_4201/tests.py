import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 3 2\n..#\n###\n') == '5\n'
    assert solve('2 3 4\n..#\n###\n') == '1\n'
    assert solve('2 2 3\n##\n##\n') == '0\n'
    assert solve('6 6 8\n..##..\n.#..#.\n#....#\n######\n#....#\n#....#\n') == '208\n'
    assert solve('1 1 1\n#\n') == '1\n'
    assert solve('6 6 36\n######\n######\n######\n######\n######\n######\n') == '1\n'
    assert solve('6 6 1\n#.....\n.#....\n..#...\n...#..\n....#.\n.....#\n') == '1458\n'
    assert solve('6 6 1\n......\n......\n......\n......\n......\n......\n') == '0\n'
    assert solve('4 5 14\n#####\n#####\n#####\n#####\n') == '0\n'
    assert solve('6 6 3\n.#####\n..####\n...###\n....##\n.....#\n......\n') == '648\n'
    assert solve('6 6 4\n...#..\n...###\n.####.\n.#....\n..###.\n.#..##\n') == '572\n'
    assert solve('6 6 1\n#..#..\n#.....\n......\n......\n......\n.#....\n') == '1472\n'
    assert solve('1 6 1\n.#.#.#\n') == '24\n'
    assert solve('6 1 3\n#\n#\n#\n#\n#\n.\n') == '20\n'
    assert solve('6 6 1\n......\n......\n......\n..#...\n......\n......\n') == '1024\n'
    assert solve('2 5 2\n.....\n....#\n') == '0\n'
    print('OK')

if __name__ == '__main__':
    main()
