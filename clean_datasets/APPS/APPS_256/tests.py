import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1 100\n100 1\n99 99\n99 99\n') == 'Team 1\n'
    assert solve('1 1\n2 2\n3 3\n2 2\n') == 'Team 2\n'
    assert solve('3 3\n2 2\n1 1\n2 2\n') == 'Draw\n'
    assert solve('80 79\n79 30\n80 81\n40 80\n') == 'Team 2\n'
    assert solve('10 10\n4 9\n8 9\n7 6\n') == 'Team 1\n'
    assert solve('10 2\n9 3\n3 1\n9 4\n') == 'Draw\n'
    assert solve('6 3\n6 10\n2 5\n4 4\n') == 'Team 1\n'
    assert solve('8 7\n1 5\n7 4\n8 8\n') == 'Draw\n'
    assert solve('2 7\n8 4\n4 6\n10 8\n') == 'Draw\n'
    assert solve('8 3\n4 9\n6 1\n5 6\n') == 'Team 1\n'
    assert solve('10 5\n3 1\n1 9\n1 2\n') == 'Draw\n'
    assert solve('6 5\n10 6\n8 1\n3 2\n') == 'Draw\n'
    assert solve('6 2\n7 5\n5 4\n8 6\n') == 'Draw\n'
    assert solve('1 10\n1 10\n1 1\n7 8\n') == 'Draw\n'
    assert solve('16 7\n9 3\n11 2\n11 4\n') == 'Draw\n'
    assert solve('20 17\n14 10\n10 7\n19 18\n') == 'Draw\n'
    assert solve('12 7\n3 17\n4 15\n2 8\n') == 'Draw\n'
    assert solve('8 14\n8 12\n7 20\n14 6\n') == 'Draw\n'
    assert solve('4 4\n4 15\n2 4\n10 12\n') == 'Draw\n'
    assert solve('4 10\n9 9\n9 12\n13 10\n') == 'Team 2\n'
    print('OK')

if __name__ == '__main__':
    main()
