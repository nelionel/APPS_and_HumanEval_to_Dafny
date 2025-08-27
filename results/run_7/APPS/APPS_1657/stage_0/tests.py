import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1\n2 2\n2 1000\n') == '2.0000000000'
    assert solve('1 100\n1 1\n') == '-1\n'
    assert solve('3 5\n4 3\n5 2\n6 1\n') == '0.5000000000'
    assert solve('1 1\n1 87\n') == '-1\n'
    assert solve('1 1\n100 77\n') == '0.7777777778'
    assert solve('5 10\n3 81\n3 49\n1 20\n1 12\n1 30\n') == '-1\n'
    assert solve('5 10\n4 3\n1 54\n2 57\n2 31\n1 99\n') == '-1\n'
    assert solve('5 10\n2 81\n3 31\n4 49\n1 35\n1 67\n') == '263.0000000000'
    assert solve('10 1\n1 92\n1 92\n1 92\n1 92\n1 92\n1 92\n1 92\n1 92\n1 92\n1 92\n') == '102.2222222222'
    assert solve('10 1\n1 16\n1 16\n1 16\n1 16\n1 16\n1 16\n1 16\n1 16\n1 16\n1 16\n') == '17.7777777778'
    assert solve('10 1\n1 40\n1 40\n1 40\n1 40\n1 40\n1 40\n1 40\n1 40\n1 40\n1 40\n') == '44.4444444444'
    assert solve('2 1\n1 10\n1 10\n') == '20.0000000000'
    assert solve('20 16807\n75250 50074\n43659 8931\n11273 27545\n50879 77924\n37710 64441\n38166 84493\n43043 7988\n22504 82328\n31730 78841\n42613 44304\n33170 17710\n97158 29561\n70934 93100\n80279 51817\n95336 99098\n7827 13513\n29268 23811\n77634 80980\n79150 36580\n58822 11968\n') == '0.2244225704'
    print('OK')

if __name__ == '__main__':
    main()
