import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\n') == '5\n'
    assert solve('10 3\n') == '147\n'
    assert solve('314159265 35\n') == '457397712\n'
    assert solve('1000000000 100\n') == '926307829\n'
    assert solve('900000000 89\n') == '780773257\n'
    assert solve('899999999 92\n') == '409296605\n'
    assert solve('900000001 97\n') == '212445492\n'
    assert solve('243551227 80\n') == '644200854\n'
    assert solve('1 100\n') == '1\n'
    assert solve('779283406 99\n') == '487694749\n'
    assert solve('16 20\n') == '222760788\n'
    assert solve('123454321 88\n') == '968285458\n'
    assert solve('123454320 80\n') == '160599768\n'
    assert solve('123454322 68\n') == '73286229\n'
    assert solve('2 100\n') == '470199269\n'
    print('OK')

if __name__ == '__main__':
    main()
