import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n4 5 7\n') == 'Conan\n'
    assert solve('2\n1 1\n') == 'Agasa\n'
    assert solve('10\n38282 53699 38282 38282 38282 38282 38282 38282 38282 38282\n') == 'Conan\n'
    assert solve('10\n50165 50165 50165 50165 50165 50165 50165 50165 50165 50165\n') == 'Agasa\n'
    assert solve('10\n83176 83176 83176 23495 83176 8196 83176 23495 83176 83176\n') == 'Conan\n'
    assert solve('10\n32093 36846 32093 32093 36846 36846 36846 36846 36846 36846\n') == 'Conan\n'
    assert solve('3\n1 2 3\n') == 'Conan\n'
    assert solve('4\n2 3 4 5\n') == 'Conan\n'
    assert solve('10\n30757 30757 33046 41744 39918 39914 41744 39914 33046 33046\n') == 'Conan\n'
    assert solve('10\n50096 50096 50096 50096 50096 50096 28505 50096 50096 50096\n') == 'Conan\n'
    assert solve('10\n54842 54842 54842 54842 57983 54842 54842 57983 57983 54842\n') == 'Conan\n'
    assert solve('10\n87900 87900 5761 87900 87900 87900 5761 87900 87900 87900\n') == 'Agasa\n'
    assert solve('10\n53335 35239 26741 35239 35239 26741 35239 35239 53335 35239\n') == 'Agasa\n'
    assert solve('10\n75994 64716 75994 64716 75994 75994 56304 64716 56304 64716\n') == 'Agasa\n'
    assert solve('1\n1\n') == 'Conan\n'
    assert solve('5\n2 2 1 1 1\n') == 'Conan\n'
    assert solve('5\n1 4 4 5 5\n') == 'Conan\n'
    assert solve('3\n1 3 3\n') == 'Conan\n'
    assert solve('3\n2 2 2\n') == 'Conan\n'
    assert solve('5\n1 1 1 2 2\n') == 'Conan\n'
    print('OK')

if __name__ == '__main__':
    main()
