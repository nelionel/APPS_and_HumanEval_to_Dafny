import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n><>\nv^v\n') == 'NO\n'
    assert solve('4 6\n<><>\nv^v^v^\n') == 'YES\n'
    assert solve('2 2\n<>\nv^\n') == 'YES\n'
    assert solve('2 2\n>>\n^v\n') == 'NO\n'
    assert solve('3 3\n>><\n^^v\n') == 'YES\n'
    assert solve('3 4\n>><\n^v^v\n') == 'YES\n'
    assert solve('3 8\n>><\nv^^^^^^^\n') == 'NO\n'
    assert solve('7 2\n<><<<<>\n^^\n') == 'NO\n'
    assert solve('4 5\n><<<\n^^^^v\n') == 'YES\n'
    assert solve('2 20\n><\n^v^^v^^v^^^v^vv^vv^^\n') == 'NO\n'
    assert solve('2 20\n<>\nv^vv^v^^vvv^^^v^vvv^\n') == 'YES\n'
    assert solve('20 2\n<><<><<>><<<>><><<<<\n^^\n') == 'NO\n'
    assert solve('20 2\n><>><>><>><<<><<><><\n^v\n') == 'YES\n'
    assert solve('11 12\n><<<><><<>>\nvv^^^^vvvvv^\n') == 'NO\n'
    assert solve('4 18\n<<>>\nv^v^v^^vvvv^v^^vv^\n') == 'YES\n'
    assert solve('16 11\n<<<<>><><<<<<><<\nvv^v^vvvv^v\n') == 'NO\n'
    assert solve('14 7\n><<<<>>>>>>><<\nvv^^^vv\n') == 'NO\n'
    assert solve('5 14\n<<><>\nv^vv^^vv^v^^^v\n') == 'NO\n'
    assert solve('8 18\n>>>><>>>\nv^vv^v^^^^^vvv^^vv\n') == 'NO\n'
    assert solve('18 18\n<<><>><<>><>><><<<\n^^v^v^vvvv^v^vv^vv\n') == 'NO\n'
    print('OK')

if __name__ == '__main__':
    main()
