import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1\n3\n20\n38\n56\n') == '1\n2\n5\n2\n0\n'
    assert solve('4\n2132\n506\n999999999\n1000000000\n') == '8\n2\n9\n8\n'
    assert solve('1\n388645\n') == '3\n'
    assert solve('1\n472069\n') == '4\n'
    assert solve('1\n555493\n') == '2\n'
    assert solve('1\n671621\n') == '3\n'
    assert solve('1\n755045\n') == '4\n'
    assert solve('1\n838469\n') == '4\n'
    assert solve('1\n921893\n') == '8\n'
    assert solve('1\n123151223\n') == '7\n'
    assert solve('2\n555831672\n1395496\n') == '5\n1\n'
    assert solve('10\n1\n10\n100\n1000\n10000\n100000\n1000000\n10000000\n100000000\n1000000000\n') == '1\n4\n1\n4\n9\n2\n6\n2\n6\n8\n'
    print('OK')

if __name__ == '__main__':
    main()
