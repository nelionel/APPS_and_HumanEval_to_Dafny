import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n1 2\n1 2\n1 2\n') == '499122177\n'
    assert solve('2\n42 1337\n13 420\n') == '578894053\n'
    assert solve('2\n1 1\n0 0\n') == '1\n'
    assert solve('2\n1 1\n1 1\n') == '1\n'
    assert solve('2\n1 1\n0 1\n') == '1\n'
    assert solve('2\n0 1\n0 1\n') == '249561089\n'
    assert solve('2\n0 0\n0 1\n') == '499122177\n'
    assert solve('2\n0 0\n0 1\n') == '499122177\n'
    assert solve('2\n0 0\n0 1\n') == '499122177\n'
    assert solve('2\n0 1\n1 1\n') == '499122177\n'
    assert solve('2\n10 34\n17 26\n') == '818560370\n'
    assert solve('2\n12 19\n39 69\n') == '0\n'
    assert solve('2\n25 29\n29 78\n') == '930363737\n'
    assert solve('2\n3 38\n52 99\n') == '0\n'
    assert solve('2\n14 49\n41 52\n') == '228764331\n'
    assert solve('2\n21 93\n15 70\n') == '982860451\n'
    assert solve('2\n1378 72243\n23169 96615\n') == '872616547\n'
    assert solve('2\n6509 18946\n66363 93596\n') == '0\n'
    assert solve('2\n40776 60862\n20449 79682\n') == '447250007\n'
    assert solve('2\n50696 78430\n1009 98884\n') == '161808275\n'
    print('OK')

if __name__ == '__main__':
    main()
