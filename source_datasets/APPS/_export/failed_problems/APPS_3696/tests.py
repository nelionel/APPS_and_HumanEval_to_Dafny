import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('1\n') == '1\n0 1\n0\n1\n'
    assert solve('2\n') == '2\n-1 0 1\n1\n0 1\n'
    assert solve('3\n') == '3\n0 0 0 1\n2\n-1 0 1\n'
    assert solve('4\n') == '4\n1 0 -1 0 1\n3\n0 0 0 1\n'
    assert solve('5\n') == '5\n0 1 0 0 0 1\n4\n1 0 -1 0 1\n'
    assert solve('6\n') == '6\n1 0 0 0 1 0 1\n5\n0 1 0 0 0 1\n'
    assert solve('7\n') == '7\n0 0 0 0 0 0 0 1\n6\n1 0 0 0 1 0 1\n'
    assert solve('8\n') == '8\n-1 0 0 0 -1 0 -1 0 1\n7\n0 0 0 0 0 0 0 1\n'
    assert solve('9\n') == '9\n0 -1 0 0 0 -1 0 0 0 1\n8\n-1 0 0 0 -1 0 -1 0 1\n'
    assert solve('10\n') == '10\n1 0 -1 0 1 0 0 0 -1 0 1\n9\n0 -1 0 0 0 -1 0 0 0 1\n'
    assert solve('11\n') == '11\n0 0 0 -1 0 0 0 0 0 0 0 1\n10\n1 0 -1 0 1 0 0 0 -1 0 1\n'
    assert solve('12\n') == '12\n1 0 -1 0 0 0 0 0 -1 0 1 0 1\n11\n0 0 0 -1 0 0 0 0 0 0 0 1\n'
    assert solve('13\n') == '13\n0 1 0 0 0 0 0 0 0 -1 0 0 0 1\n12\n1 0 -1 0 0 0 0 0 -1 0 1 0 1\n'
    assert solve('14\n') == '14\n1 0 0 0 0 0 0 0 -1 0 0 0 1 0 1\n13\n0 1 0 0 0 0 0 0 0 -1 0 0 0 1\n'
    assert solve('15\n') == '15\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1\n14\n1 0 0 0 0 0 0 0 -1 0 0 0 1 0 1\n'
    assert solve('16\n') == '16\n-1 0 0 0 0 0 0 0 1 0 0 0 -1 0 -1 0 1\n15\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1\n'
    assert solve('17\n') == '17\n0 -1 0 0 0 0 0 0 0 1 0 0 0 -1 0 0 0 1\n16\n-1 0 0 0 0 0 0 0 1 0 0 0 -1 0 -1 0 1\n'
    assert solve('18\n') == '18\n1 0 -1 0 0 0 0 0 -1 0 1 0 1 0 0 0 -1 0 1\n17\n0 -1 0 0 0 0 0 0 0 1 0 0 0 -1 0 0 0 1\n'
    assert solve('19\n') == '19\n0 0 0 -1 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 1\n18\n1 0 -1 0 0 0 0 0 -1 0 1 0 1 0 0 0 -1 0 1\n'
    assert solve('20\n') == '20\n-1 0 1 0 -1 0 0 0 1 0 -1 0 0 0 0 0 1 0 -1 0 1\n19\n0 0 0 -1 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 1\n'
    print('OK')

if __name__ == '__main__':
    main()
