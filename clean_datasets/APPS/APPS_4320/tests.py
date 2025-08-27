import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7\n3\n6\n7\n21\n28\n999999999\n999999984\n') == '1\n2\n1\n7\n4\n333333333\n333333328\n'
    assert solve('1\n6\n') == '2\n'
    assert solve('1\n109123\n') == '15589\n'
    assert solve('1\n9823263\n') == '3274421\n'
    assert solve('1\n7\n') == '1\n'
    assert solve('1\n36996333\n') == '12332111\n'
    assert solve('1\n48391\n') == '6913\n'
    assert solve('2\n6\n7\n') == '2\n1\n'
    assert solve('3\n3\n6\n7\n') == '1\n2\n1\n'
    assert solve('5\n7\n21\n28\n999999999\n999999984\n') == '1\n7\n4\n333333333\n333333328\n'
    assert solve('53\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n3\n') == '1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n1\n'
    print('OK')

if __name__ == '__main__':
    main()
