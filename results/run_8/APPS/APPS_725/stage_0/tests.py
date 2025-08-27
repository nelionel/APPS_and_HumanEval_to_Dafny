import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('2 2\nC M\nY Y\n') == '#Color'
    assert solve('3 2\nW W\nW W\nB B\n') == '#Black&White'
    assert solve('1 1\nW\n') == '#Black&White'
    assert solve('2 3\nW W W\nB G Y\n') == '#Color'
    assert solve('1 1\nW\n') == '#Black&White'
    assert solve('5 5\nW G B Y M\nG B Y M C\nB Y M C W\nY M C W G\nM C W G B\n') == '#Color'
    assert solve('1 6\nC M Y W G B\n') == '#Color'
    assert solve('1 3\nW G B\n') == '#Black&White'
    assert solve('1 1\nW\n') == '#Black&White'
    assert solve('5 5\nW G B W G\nG B W G B\nB W G B W\nW G B W G\nG B W G B\n') == '#Black&White'
    assert solve('2 3\nW W W\nB G C\n') == '#Color'
    assert solve('2 3\nW W W\nB G M\n') == '#Color'
    assert solve('3 3\nC B W\nB Y M\nB B W\n') == '#Color'
    assert solve('1 3\nW C W\n') == '#Color'
    assert solve('3 3\nB W B\nB C W\nB W W\n') == '#Color'
    assert solve('1 2\nW Y\n') == '#Color'
    assert solve('1 1\nG\n') == '#Black&White'
    assert solve('1 3\nB G W\n') == '#Black&White'
    assert solve('2 2\nW W\nB C\n') == '#Color'
    assert solve('1 1\nM\n') == '#Color'
    print('OK')

if __name__ == '__main__':
    main()
