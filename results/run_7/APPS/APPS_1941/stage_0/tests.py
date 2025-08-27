import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 1 4\n1 5 3\n3 3 10\n7 10 2\n6 4 8\n') == '4\n-1\n8\n-1\n'
    assert solve('1 5 2\n1 5 10\n2 7 4\n') == '1\n2\n'
    assert solve('1 1 4\n1 1000000 1000000\n1 1 1000000\n1 1000000 1\n1 1 1\n') == '1000000\n1\n1413\n1\n'
    assert solve('1000000 1000000 1\n1000000 1000000 1000000\n') == '-1\n'
    assert solve('999999 1000000 1\n1 1000000 1000000\n') == '1\n'
    assert solve('1 1000000 1\n1 1000000 1000000\n') == '1\n'
    assert solve('1 5000 1\n1 1000000 1000000\n') == '200\n'
    assert solve('1 1 1\n1 1000000 1000000\n') == '1000000\n'
    assert solve('447 74474 4\n47 777474 747\n74 744744 74477\n477 477447 777\n7 477777 444444\n') == '-1\n-1\n-1\n7\n'
    print('OK')

if __name__ == '__main__':
    main()
