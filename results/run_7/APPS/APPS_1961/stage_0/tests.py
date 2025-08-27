import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n###\n#.#\n###\n') == 'YES'
    assert solve('3 3\n###\n###\n###\n') == 'NO'
    assert solve('4 3\n###\n###\n###\n###\n') == 'YES'
    assert solve('5 7\n.......\n.#####.\n.#.#.#.\n.#####.\n.......\n') == 'YES'
    assert solve('3 4\n####\n#.##\n####\n') == 'NO'
    assert solve('5 8\n........\n.######.\n.######.\n.######.\n........\n') == 'YES'
    assert solve('3 3\n...\n...\n...\n') == 'YES'
    assert solve('8 8\n.#.#.#.#\n#.#.#.#.\n.#.#.#.#\n#.#.#.#.\n.#.#.#.#\n#.#.#.#.\n.#.#.#.#\n#.#.#.#.\n') == 'NO'
    assert solve('5 7\n.......\n.######\n.#.#.##\n.######\n.......\n') == 'NO'
    print('OK')

if __name__ == '__main__':
    main()
