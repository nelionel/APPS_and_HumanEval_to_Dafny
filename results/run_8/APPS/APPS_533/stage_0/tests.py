import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2\n3\n5\n1\n8\n') == '0 4\n'
    assert solve('3\n1\n6\n7\n25\n') == '4 4\n'
    assert solve('6\n4\n9\n10\n89\n') == '5 9\n'
    assert solve('10\n6\n5\n3\n56\n') == '4 13\n'
    assert solve('1\n8\n6\n1\n11\n') == '6 8\n'
    assert solve('8\n4\n1\n2\n9\n') == '5 8\n'
    assert solve('1000\n1000\n1000\n1000\n1456999\n') == '0 1456\n'
    assert solve('8\n2\n6\n7\n34\n') == '0 5\n'
    assert solve('7\n6\n2\n6\n11\n') == '0 5\n'
    assert solve('621\n739\n132\n209\n236198\n') == '1135 1358\n'
    assert solve('998\n967\n976\n961\n1902359\n') == '989 1964\n'
    assert solve('8\n8\n3\n7\n61\n') == '0 13\n'
    assert solve('5\n8\n7\n1\n38\n') == '8 12\n'
    assert solve('4\n7\n1\n10\n60\n') == '0 9\n'
    assert solve('1\n7\n2\n3\n5\n') == '0 2\n'
    assert solve('4\n5\n8\n5\n54\n') == '6 8\n'
    assert solve('9\n9\n6\n4\n28\n') == '0 7\n'
    assert solve('1\n1\n1\n1\n1\n') == '1 1\n'
    assert solve('1\n1\n1\n1\n2\n') == '2 2\n'
    assert solve('1000\n1000\n1000\n1000\n1999999\n') == '1999 1999\n'
    print('OK')

if __name__ == '__main__':
    main()
