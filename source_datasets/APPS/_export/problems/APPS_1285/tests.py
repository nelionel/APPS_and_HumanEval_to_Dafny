import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('8\nE7\nE7\nE7\n00\n00\nE7\nE7\nE7\n') == '1\n'
    assert solve('4\n7\nF\nF\nF\n') == '1\n'
    assert solve('8\n0F\n0F\nF0\nF0\n0F\n0F\nF0\nF0\n') == '2\n'
    assert solve('12\nFC0\nFC0\nFC0\nFC0\nFC0\nFC0\nFC0\nFC0\nFC0\nFC0\nFC0\nFC0\n') == '6\n'
    assert solve('16\nFFC0\nFFC0\nFFC0\nFFC0\nFFC0\nFFC0\nFFC0\nFFC0\nFFC0\nFFC0\nFFC0\nFFC0\nFFC0\nFFC0\nFFC0\nFFC0\n') == '2\n'
    assert solve('4\n3\nC\n3\nC\n') == '1\n'
    assert solve('4\n0\n0\n0\n1\n') == '1\n'
    assert solve('4\nA\nA\nA\nA\n') == '1\n'
    assert solve('4\n3\n3\n3\n3\n') == '2\n'
    assert solve('4\nE\nE\nE\nE\n') == '1\n'
    assert solve('8\nCD\nCD\nCD\nCD\nCE\nCE\nCE\nCE\n') == '1\n'
    assert solve('12\n100\n100\n100\n100\n100\n100\n100\n100\n100\n100\n100\n100\n') == '1\n'
    assert solve('12\nE38\nE38\nE38\nE38\nE38\nE38\nE38\nE38\nE38\nE38\nE38\nE38\n') == '3\n'
    assert solve('8\nFF\nFF\n00\n00\nFF\nFF\n00\n00\n') == '2\n'
    assert solve('4\nF\n0\nF\n0\n') == '1\n'
    assert solve('8\n33\n33\n33\n33\n33\n33\n11\n11\n') == '1\n'
    assert solve('12\nFFF\nFFF\nFFF\nFFF\nFFF\nFFF\nFFF\nFFF\nFFF\nFFF\nFC1\nFC1\n') == '1\n'
    assert solve('12\nFFF\nFFF\nFFF\nFFF\nFFF\nFFF\nFC0\nFC0\nFC0\nF11\nF11\nF11\n') == '1\n'
    assert solve('12\nFFF\nFFF\nFFF\nFFF\nFFF\nFFF\nFC0\nFC0\nFC3\nFC3\nFC1\nFC1\n') == '1\n'
    assert solve('4\n3\nF\nF\nF\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
