import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n.#...\n####.\n.####\n...#.\n.....\n') == 'YES\n'
    assert solve('4\n####\n####\n####\n####\n') == 'NO\n'
    assert solve('6\n.#....\n####..\n.####.\n.#.##.\n######\n.#..#.\n') == 'YES\n'
    assert solve('6\n.#..#.\n######\n.####.\n.####.\n######\n.#..#.\n') == 'NO\n'
    assert solve('3\n...\n...\n...\n') == 'YES\n'
    assert solve('5\n.....\n.#...\n####.\n.####\n...#.\n') == 'YES\n'
    assert solve('5\n#....\n###..\n.###.\n..##.\n..##.\n') == 'NO\n'
    assert solve('10\n....#...#.\n.#.###.###\n#####.#.#.\n.#######..\n.#.##.#.#.\n######.###\n.#..#.#.#.\n.#..#####.\n##########\n.#..#...#.\n') == 'YES\n'
    assert solve('10\n.#...#..#.\n..#.#.####\n.#####.##.\n.#########\n#####..##.\n.####..###\n...##...#.\n.#.####...\n###.####..\n.#....#...\n') == 'NO\n'
    assert solve('4\n....\n.#..\n....\n....\n') == 'NO\n'
    assert solve('8\n.#...##.\n##.##.#.\n#....##.\n#.###.##\n...##..#\n#..#.##.\n#..#.#..\n#....###\n') == 'NO\n'
    assert solve('15\n.#...##.##.....\n.###.#.#.##..#.\n##.#####......#\n#....###.#..#..\n#.##.#.###.###.\n.###....#.###.#\n##.....##..#...\n.#.########...#\n##..#..##..#.##\n#...#....##....\n.......#.......\n.#..#.#.####...\n.#..#...#..###.\n#..#.#..#......\n###.....##....#\n') == 'NO\n'
    assert solve('7\n.......\n.......\n.......\n.......\n.....#.\n....###\n.....#.\n') == 'YES\n'
    assert solve('3\n...\n...\n...\n') == 'YES\n'
    assert solve('9\n.#.#....#\n#.#.....#\n.#..#..#.\n#.#....##\n...#...#.\n#..###.#.\n....#..##\n.#.###...\n....##..#\n') == 'NO\n'
    assert solve('5\n#####\n.....\n.....\n.....\n.....\n') == 'NO\n'
    assert solve('5\n#...#\n.....\n..#..\n.....\n#...#\n') == 'NO\n'
    assert solve('3\n###\n##.\n...\n') == 'NO\n'
    assert solve('4\n....\n..#.\n.###\n....\n') == 'NO\n'
    assert solve('3\n.#.\n#.#\n.#.\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
