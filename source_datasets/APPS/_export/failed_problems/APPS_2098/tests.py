import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n3 4\n1 4\n3 4\n') == 'YES\n1 3\n3 2\n2 4\n'
    assert solve('3\n1 3\n1 3\n') == 'NO\n'
    assert solve('3\n1 2\n2 3\n') == 'NO\n'
    assert solve('15\n10 15\n12 15\n6 15\n8 15\n2 15\n3 15\n10 15\n13 15\n5 15\n7 15\n11 15\n4 14\n1 15\n14 15\n') == 'NO\n'
    assert solve('15\n9 15\n6 15\n12 15\n3 14\n14 15\n11 15\n6 15\n7 15\n10 15\n4 15\n1 15\n13 15\n2 15\n9 15\n') == 'NO\n'
    assert solve('15\n13 15\n9 15\n6 15\n14 15\n4 15\n7 15\n11 15\n5 15\n8 15\n2 15\n12 15\n4 15\n12 14\n1 15\n') == 'NO\n'
    assert solve('2\n1 2\n') == 'YES\n1 2\n'
    print('OK')

if __name__ == '__main__':
    main()
