import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n100 30\n40 10\n') == '942477.796077000\n'
    assert solve('4\n1 1\n9 7\n1 4\n10 7\n') == '3983.539484752\n'
    assert solve('3\n2 2\n1 1\n3 3\n') == '109.955742876\n'
    assert solve('3\n2 2\n3 3\n1 1\n') == '109.955742876\n'
    assert solve('3\n3 3\n1 1\n2 2\n') == '84.823001647\n'
    assert solve('3\n1 1\n2 2\n3 3\n') == '113.097335529\n'
    assert solve('3\n1 1\n3 3\n2 2\n') == '87.964594301\n'
    assert solve('3\n3 3\n2 2\n1 1\n') == '84.823001647\n'
    assert solve('1\n1 1\n') == '3.141592654\n'
    assert solve('2\n1 1\n2 2\n') == '28.274333882\n'
    assert solve('2\n2 2\n1 1\n') == '25.132741229\n'
    assert solve('4\n1 1\n2 2\n3 3\n4 4\n') == '314.159265359\n'
    assert solve('4\n1 1\n2 2\n4 4\n3 3\n') == '229.336263712\n'
    assert solve('4\n1 1\n3 3\n2 2\n4 4\n') == '289.026524130\n'
    assert solve('4\n1 1\n3 3\n4 4\n2 2\n') == '289.026524130\n'
    assert solve('4\n1 1\n4 4\n2 2\n3 3\n') == '204.203522483\n'
    assert solve('4\n1 1\n4 4\n3 3\n2 2\n') == '204.203522483\n'
    assert solve('4\n2 2\n1 1\n3 3\n4 4\n') == '311.017672705\n'
    assert solve('4\n2 2\n1 1\n4 4\n3 3\n') == '226.194671058\n'
    assert solve('4\n2 2\n3 3\n1 1\n4 4\n') == '311.017672705\n'
    print('OK')

if __name__ == '__main__':
    main()
