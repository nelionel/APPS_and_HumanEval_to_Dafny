import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n3 5\n1 2\n3 4\n2 1000000000\n1 1\n999999999 999999999\n10 3\n5 10\n7 8\n') == '7\n2000000000\n0\n'
    assert solve('1\n200000 88635750\n4971058 40181766\n6012372 78925196\n') == '0\n'
    assert solve('1\n200000 598920770\n24529366 24846325\n35694819 90253337\n') == '703962247\n'
    assert solve('1\n1 1\n1 1\n1 1\n') == '2\n'
    assert solve('1\n4 9\n4 10\n5 5\n') == '9\n'
    assert solve('1\n1 1\n3 3\n1 1\n') == '3\n'
    assert solve('1\n3 100\n1 1\n1 1\n') == '200\n'
    assert solve('1\n1 100\n1 1\n1 1\n') == '200\n'
    assert solve('1\n1 6\n5 9\n5 9\n') == '4\n'
    assert solve('1\n2 10\n1 1\n1 1\n') == '20\n'
    assert solve('1\n1 2\n1 2\n1 2\n') == '2\n'
    assert solve('1\n2 10\n1 5\n3 3\n') == '12\n'
    assert solve('1\n11 111\n4 4\n4 4\n') == '222\n'
    assert solve('1\n4 52\n3 5\n3 5\n') == '88\n'
    assert solve('1\n10 10\n1 1\n1 1\n') == '20\n'
    assert solve('2\n3 5\n1 2\n1 2\n3 5\n1 1\n1 1\n') == '4\n10\n'
    print('OK')

if __name__ == '__main__':
    main()
