import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 4\n>>>>\n>>>>\n>>>>\n') == 'Yes\n2 2 2 \n1 1 1 1 \n'
    assert solve('3 3\n>>>\n<<<\n>>>\n') == 'Yes\n3 1 3 \n2 2 2 \n'
    assert solve('3 2\n==\n=<\n==\n') == 'No\n'
    assert solve('1 1\n<\n') == 'Yes\n1 \n2 \n'
    assert solve('1 1\n=\n') == 'Yes\n1 \n1 \n'
    assert solve('3 3\n<<<\n<<=\n<<=\n') == 'Yes\n1 2 2 \n3 3 2 \n'
    assert solve('3 3\n><>\n>><\n><<\n') == 'No\n'
    assert solve('11 23\n>><>>>>>>>><>>>>>>>>>>>\n<<<>>>>>>>><>><><>>><>>\n<<<>><<<><><><<><<>><>>\n><<>>>>>>>><>><><>>><>>\n<<<>>><<><><>><><<>><>>\n<<<>>><<><><>><><<>><>>\n><<>>>>>>>><>>>>>>>>>>>\n><<>>>>>>>><>>>>>>>><>>\n><<>>>>>>>><>>>>>>>>>>>\n<<<<<<<<<<<<<><<<<<<<<<\n<<<<<<<<<<<<<<<<<<<<<<<\n') == 'No\n'
    assert solve('3 2\n<>\n<=\n>>\n') == 'Yes\n2 1 4 \n3 1 \n'
    assert solve('2 3\n>>>\n==<\n') == 'Yes\n3 1 \n1 1 2 \n'
    assert solve('3 3\n===\n===\n===\n') == 'Yes\n1 1 1 \n1 1 1 \n'
    assert solve('3 3\n=<>\n>>>\n=<=\n') == 'No\n'
    assert solve('3 1\n>\n<\n<\n') == 'Yes\n3 1 1 \n2 \n'
    assert solve('2 2\n<>\n>>\n') == 'Yes\n2 4 \n3 1 \n'
    assert solve('10 24\n<><>>>><>>><>>>>>>>><<>>\n<><>>>><>>><>>>>>>>><<>>\n>><>>>><>>><>>>>>>>><>>>\n<<<><><<<<<<><<><>>><<<>\n<<<=<=<<<<<<><<=<>==<<<>\n>><>>>><>>><>>>>>>>><>>>\n>>>>>>>>>>>>>>>>>>>>>>>>\n<<<<<<<<<<<<=<<<<=<<<<<<\n<><>>>><>>><>>>>>>>><<>>\n<><>>>><>>><>>>>>>>><<>>\n') == 'Yes\n6 6 8 4 3 8 10 1 6 6 \n7 5 9 3 5 3 5 9 5 5 5 9 1 5 5 3 5 1 3 3 9 7 5 2 \n'
    print('OK')

if __name__ == '__main__':
    main()
