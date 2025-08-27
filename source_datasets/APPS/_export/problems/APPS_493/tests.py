import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('14\n.L.R...LR..L..\n') == '4\n'
    assert solve('5\nR....\n') == '0\n'
    assert solve('1\n.\n') == '1\n'
    assert solve('1\nL\n') == '0\n'
    assert solve('1\nR\n') == '0\n'
    assert solve('2\nL.\n') == '1\n'
    assert solve('2\nRL\n') == '0\n'
    assert solve('2\n..\n') == '2\n'
    assert solve('10\nR........L\n') == '0\n'
    assert solve('9\nR.......L\n') == '1\n'
    assert solve('6\n..L.RL\n') == '1\n'
    assert solve('34\n..R...L..RL..RLRLR...L....R....L..\n') == '14\n'
    assert solve('2\nLR\n') == '0\n'
    assert solve('2\n.R\n') == '1\n'
    assert solve('3\n...\n') == '3\n'
    assert solve('2\nR.\n') == '0\n'
    assert solve('2\n.L\n') == '0\n'
    assert solve('3\nRLR\n') == '0\n'
    assert solve('3\nLRL\n') == '0\n'
    assert solve('5\n.L.R.\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
