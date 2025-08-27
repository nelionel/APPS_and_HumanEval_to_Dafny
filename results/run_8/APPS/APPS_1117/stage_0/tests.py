import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 4\n4 6\n3 5\n') == 'YES\n'
    assert solve('2\n3 4\n5 5\n') == 'NO\n'
    assert solve('10\n4 3\n1 1\n6 5\n4 5\n2 4\n9 5\n7 9\n9 2\n4 10\n10 1\n') == 'NO\n'
    assert solve('10\n241724251 76314740\n80658193 177743680\n213953908 406274173\n485639518 859188055\n103578427 56645210\n611931853 374099541\n916667853 408945969\n677773241 808703176\n575586508 440395988\n450102404 244301685\n') == 'NO\n'
    assert solve('10\n706794178 103578427\n431808055 641644550\n715688799 406274173\n767234853 345348548\n241724251 408945969\n808703176 213953908\n185314264 16672343\n553496707 152702033\n105991807 76314740\n61409204 244301685\n') == 'YES\n'
    assert solve('1\n1 1\n') == 'YES\n'
    assert solve('4\n10 10\n8 8\n8 15\n9 9\n') == 'NO\n'
    assert solve('4\n10 10\n8 8\n8 9\n9 9\n') == 'NO\n'
    assert solve('3\n3 4\n4 5\n5 5\n') == 'NO\n'
    assert solve('3\n10 10\n5 5\n10 10\n') == 'NO\n'
    assert solve('3\n5 5\n4 6\n5 5\n') == 'NO\n'
    assert solve('3\n5 7\n3 9\n8 10\n') == 'NO\n'
    assert solve('3\n10 10\n1 1\n2 2\n') == 'NO\n'
    assert solve('3\n3 5\n1 2\n3 4\n') == 'NO\n'
    assert solve('3\n4 8\n6 25\n12 12\n') == 'NO\n'
    assert solve('3\n3 5\n4 10\n6 6\n') == 'NO\n'
    assert solve('3\n200 200\n300 20\n50 50\n') == 'NO\n'
    assert solve('3\n5 3\n6 4\n5 5\n') == 'NO\n'
    assert solve('4\n5 5\n4 6\n4 4\n5 5\n') == 'NO\n'
    assert solve('3\n10 10\n1 100\n20 20\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
