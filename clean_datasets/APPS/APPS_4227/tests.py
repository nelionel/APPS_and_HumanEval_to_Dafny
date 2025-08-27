import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\n1 2\n1 3\n2 3\n') == '2\n'
    assert solve('7 7\n1 3\n2 7\n3 4\n4 5\n4 6\n5 6\n6 7\n') == '1\n'
    assert solve('8 7\n3 7\n2 7\n1 2\n1 6\n5 6\n4 5\n4 8\n') == '0\n'
    assert solve('8 8\n6 8\n4 8\n3 4\n2 3\n2 7\n5 7\n1 5\n1 6\n') == '2\n'
    assert solve('8 7\n1 5\n2 5\n3 5\n4 5\n5 6\n5 7\n5 8\n') == '0\n'
    assert solve('8 28\n1 2\n1 3\n1 4\n1 5\n1 6\n1 7\n1 8\n2 3\n2 4\n2 5\n2 6\n2 7\n2 8\n3 4\n3 5\n3 6\n3 7\n3 8\n4 5\n4 6\n4 7\n4 8\n5 6\n5 7\n5 8\n6 7\n6 8\n7 8\n') == '5040\n'
    assert solve('2 1\n1 2\n') == '1\n'
    assert solve('4 4\n1 2\n2 3\n2 4\n3 4\n') == '2\n'
    assert solve('5 8\n1 2\n1 3\n1 4\n1 5\n2 3\n2 4\n3 4\n4 5\n') == '4\n'
    assert solve('6 12\n1 2\n1 3\n1 5\n1 6\n2 3\n2 4\n2 5\n3 5\n3 6\n4 5\n4 6\n5 6\n') == '38\n'
    assert solve('7 14\n1 4\n1 6\n1 7\n2 3\n2 4\n2 7\n3 4\n3 6\n3 7\n4 6\n4 7\n5 6\n5 7\n6 7\n') == '32\n'
    assert solve('7 19\n1 2\n1 3\n1 4\n1 5\n1 7\n2 3\n2 4\n2 6\n2 7\n3 4\n3 5\n3 6\n3 7\n4 5\n4 6\n4 7\n5 6\n5 7\n6 7\n') == '408\n'
    assert solve('8 18\n1 2\n1 4\n1 6\n1 8\n2 4\n2 5\n2 8\n3 4\n3 5\n3 6\n3 8\n4 5\n4 8\n5 7\n5 8\n6 7\n6 8\n7 8\n') == '162\n'
    assert solve('8 24\n1 2\n1 3\n1 4\n1 5\n1 6\n1 7\n2 3\n2 4\n2 5\n2 6\n2 7\n2 8\n3 4\n3 5\n3 7\n3 8\n4 6\n4 7\n4 8\n5 6\n5 8\n6 7\n6 8\n7 8\n') == '1608\n'
    assert solve('8 27\n1 2\n1 3\n1 4\n1 5\n1 6\n1 7\n1 8\n2 3\n2 4\n2 5\n2 6\n2 7\n3 4\n3 5\n3 6\n3 7\n3 8\n4 5\n4 6\n4 7\n4 8\n5 6\n5 7\n5 8\n6 7\n6 8\n7 8\n') == '3600\n'
    print('OK')

if __name__ == '__main__':
    main()
