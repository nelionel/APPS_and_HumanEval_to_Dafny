import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\n10\n20\n30\n') == '20\n20\n10\n'
    assert solve('10\n13\n45\n46\n60\n103\n115\n126\n150\n256\n516\n') == '20\n20\n10\n0\n20\n0\n0\n20\n20\n10\n'
    assert solve('7\n100\n138\n279\n308\n396\n412\n821\n') == '20\n20\n20\n20\n20\n20\n0\n'
    assert solve('8\n0\n2\n51\n63\n69\n75\n80\n90\n') == '20\n20\n10\n0\n0\n0\n0\n20\n'
    assert solve('8\n0\n3\n5\n6\n7\n8\n9\n10\n') == '20\n20\n10\n0\n0\n0\n0\n0\n'
    assert solve('1\n0\n') == '20\n'
    print('OK')

if __name__ == '__main__':
    main()
