import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('6\nADAAAA\n') == 'Anton\n'
    assert solve('7\nDDDAADA\n') == 'Danik\n'
    assert solve('6\nDADADA\n') == 'Friendship\n'
    assert solve('10\nDDDDADDADD\n') == 'Danik\n'
    assert solve('40\nAAAAAAAAADDAAAAAAAAAAADADDAAAAAAAAAAADAA\n') == 'Anton\n'
    assert solve('200\nDDDDDDDADDDDDDAADADAADAAADAADADAAADDDADDDDDDADDDAADDDAADADDDDDADDDAAAADAAADDDDDAAADAADDDAAAADDADADDDAADDAADAAADAADAAAADDAADDADAAAADADDDAAAAAADDAADAADAADADDDAAADAAAADADDADAAAAAADADADDDADDDAADDADDDAAAAD\n') == 'Friendship\n'
    assert solve('1\nA\n') == 'Anton\n'
    assert solve('1\nD\n') == 'Danik\n'
    assert solve('2\nDA\n') == 'Friendship\n'
    assert solve('4\nDADA\n') == 'Friendship\n'
    assert solve('4\nDAAD\n') == 'Friendship\n'
    assert solve('3\nADD\n') == 'Danik\n'
    assert solve('3\nDAD\n') == 'Danik\n'
    assert solve('2\nDA\n') == 'Friendship\n'
    assert solve('379\nAADAAAAAADDAAAAAADAADADADDAAAAADADDAADAAAADDDADAAAAAAADAADAAAAAAADAAAAAAAAADAAAAAAADAAAAAAAAAAADDDADAAAAAAAADAADADAAAADAAAAAAAAAAAAAAAAADAAAADDDAADAAAAAAADAAADAAADAADDDADDAAADAAAAAADDDADDDAAADAAAADAAAAAAAAADAAADAAAAAAAAADAAAAAAAAAAAAAAAAAADADAAAAAAAAAAADAAAAADAAAADAAAAAAAAAAAAADADAADAAAAAAAADAADAAAAAAAADAAAAAAAADDDAAAAAADAAADAAAAAADAADAAAAAADAAAADADAADAAAAAADAAAADAADDAADAADAAA\n') == 'Anton\n'
    print('OK')

if __name__ == '__main__':
    main()
