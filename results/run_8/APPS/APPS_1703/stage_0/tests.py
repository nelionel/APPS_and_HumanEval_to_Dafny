import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n)\n()\n(\n') == '2\n'
    assert solve('2\n()\n()\n') == '4\n'
    assert solve('7\n()(\n)\n)(\n())\n(((\n()()()\n()\n') == '6\n'
    assert solve('6\n(\n((\n(((\n))))\n)))))\n))))))\n') == '0\n'
    assert solve('9\n(()\n((())\n(\n)\n(()()(()())))\n)\n)(()(\n)())(\n)()(\n') == '9\n'
    assert solve('2\n(((((((((()\n)))))))))\n') == '1\n'
    assert solve('1\n)(\n') == '0\n'
    assert solve('1\n()\n') == '1\n'
    assert solve('2\n(((\n)))\n') == '1\n'
    assert solve('10\n()()(\n)((\n)()(((()(\n(((()(\n)(()((\n))\n()()()()\n))()))((\n)\n))())(\n') == '2\n'
    assert solve('3\n)())(\n()(()(\n(((\n') == '0\n'
    assert solve('2\n((((((((((((((((((((((((\n))))))))))))))))))))))))\n') == '1\n'
    assert solve('2\n((\n))\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
