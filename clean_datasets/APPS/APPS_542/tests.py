import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\n1\n2\n-3\n-4\n3\n') == 'second\n'
    assert solve('3\n-1\n-2\n3\n') == 'first\n'
    assert solve('2\n4\n-4\n') == 'second\n'
    assert solve('7\n1\n2\n-3\n4\n5\n-6\n7\n') == 'first\n'
    assert solve('14\n1\n2\n3\n4\n5\n6\n7\n-8\n-9\n-10\n-11\n-12\n-13\n-14\n') == 'second\n'
    assert solve('4\n16\n12\n19\n-98\n') == 'second\n'
    assert solve('5\n-6\n-1\n-1\n5\n3\n') == 'second\n'
    assert solve('11\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n') == 'first\n'
    assert solve('1\n-534365\n') == 'second\n'
    assert solve('1\n10253033\n') == 'first\n'
    assert solve('3\n-1\n-2\n3\n') == 'first\n'
    assert solve('8\n1\n-2\n-3\n4\n5\n-6\n-7\n8\n') == 'second\n'
    assert solve('2\n1\n-1\n') == 'second\n'
    assert solve('5\n1\n2\n3\n4\n5\n') == 'first\n'
    assert solve('5\n-1\n-2\n-3\n-4\n-5\n') == 'second\n'
    assert solve('10\n-1\n-2\n-3\n-4\n-5\n5\n4\n3\n2\n1\n') == 'first\n'
    assert solve('131\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n1\n-1\n-1\n-1\n2\n') == 'first\n'
    assert solve('6\n-1\n-2\n-3\n1\n2\n3\n') == 'first\n'
    assert solve('3\n1000000000\n1000000000\n1000000000\n') == 'first\n'
    assert solve('12\n1000000000\n1000000000\n1000000000\n1000000000\n1000000000\n1000000000\n1000000000\n1000000000\n1000000000\n1000000000\n1000000000\n1000000000\n') == 'first\n'
    print('OK')

if __name__ == '__main__':
    main()
