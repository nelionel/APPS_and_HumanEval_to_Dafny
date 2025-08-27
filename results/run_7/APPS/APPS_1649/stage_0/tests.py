import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 3 2 4\n') == 'Yes\n'
    assert solve('1 2 4 8\n') == 'No\n'
    assert solve('1 1 1 1\n') == 'Yes\n'
    assert solve('1 100 50 51\n') == 'Yes\n'
    assert solve('2 100 48 50\n') == 'Yes\n'
    assert solve('63214004 4741111 4654151 63300964\n') == 'Yes\n'
    assert solve('4630987 9157337 18793476 5005153\n') == 'No\n'
    assert solve('93407609 30427494 56229544 81174201\n') == 'No\n'
    assert solve('15324185 56878650 62448990 5287827\n') == 'No\n'
    assert solve('45445415 46908390 31865171 30402196\n') == 'Yes\n'
    assert solve('1790937 16628397 5842480 8994980\n') == 'Yes\n'
    assert solve('76041209 81456309 25817729 23366690\n') == 'No\n'
    assert solve('97957785 12940168 86812983 92704508\n') == 'No\n'
    assert solve('19934766 1469480 20229328 1764043\n') == 'No\n'
    print('OK')

if __name__ == '__main__':
    main()
