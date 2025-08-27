import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('####\n.#..\n####\n....\n') == 'YES\n'
    assert solve('####\n....\n####\n....\n') == 'NO\n'
    assert solve('....\n....\n....\n....\n') == 'YES\n'
    assert solve('###.\n...#\n###.\n...#\n') == 'NO\n'
    assert solve('.##.\n#..#\n.##.\n#..#\n') == 'NO\n'
    assert solve('.#.#\n#.#.\n.#.#\n#.#.\n') == 'NO\n'
    assert solve('##..\n..##\n##..\n..##\n') == 'NO\n'
    assert solve('#.#.\n#.#.\n.#.#\n.#.#\n') == 'NO\n'
    assert solve('.#.#\n#.#.\n#.#.\n#.#.\n') == 'NO\n'
    assert solve('.#.#\n#.#.\n#.#.\n.#.#\n') == 'NO\n'
    assert solve('#.#.\n#.#.\n#.#.\n#.#.\n') == 'NO\n'
    assert solve('.#.#\n.#.#\n.#.#\n.#.#\n') == 'NO\n'
    assert solve('#..#\n.##.\n####\n####\n') == 'YES\n'
    assert solve('#.#.\n.###\n#.#.\n.###\n') == 'YES\n'
    assert solve('#..#\n.##.\n.##.\n#..#\n') == 'YES\n'
    assert solve('.##.\n.#..\n##.#\n#..#\n') == 'YES\n'
    assert solve('.##.\n##..\n#..#\n..##\n') == 'YES\n'
    assert solve('##..\n##..\n..##\n..##\n') == 'YES\n'
    assert solve('.#..\n###.\n.#.#\n..#.\n') == 'YES\n'
    assert solve('####\n#...\n#.#.\n#...\n') == 'YES\n'
    print('OK')

if __name__ == '__main__':
    main()
