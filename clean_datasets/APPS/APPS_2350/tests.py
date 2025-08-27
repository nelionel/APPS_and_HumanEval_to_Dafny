import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n1 1 2 2\n1 2 2 4\n179 1 179 100000\n5 7 5 7\n') == '2\n3\n1\n1\n'
    assert solve('1\n1 1 3 6\n') == '11\n'
    assert solve('1\n118730819 699217111 995255402 978426672\n') == '244734044025138064\n'
    assert solve('2\n57 179 1329 2007\n179 444 239 1568\n') == '2325217\n67441\n'
    print('OK')

if __name__ == '__main__':
    main()
