import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('4\n5 6 7 8\n') == '26\n'
    assert solve('5\n4 -5 9 -2 1\n') == '15\n'
    assert solve('5\n9 3 7 4 6\n') == '11\n'
    assert solve('3\n4 -5 1\n') == '-2\n'
    assert solve('3\n98 56 99\n') == '57\n'
    assert solve('1\n11\n') == '11\n'
    assert solve('2\n86 5\n') == '-91\n'
    assert solve('6\n-69 -71 51 18 27 36\n') == '182\n'
    assert solve('5\n-32 57 44 -34 66\n') == '233\n'
    assert solve('5\n-56 101 87 0 -24\n') == '268\n'
    assert solve('5\n2 -86 61 -3 -50\n') == '196\n'
    assert solve('6\n72 91 46 -72 -36 -25\n') == '250\n'
    assert solve('11\n559227829 -118401759 491756598 -50857099 491152214 -500410377 141179566 -414122877 144131087 -460846619 791017750\n') == '3779030445\n'
    assert solve('7\n565606578 -679522991 972242868 -188716049 389334363 -842909409 429930639\n') == '2912162073\n'
    assert solve('5\n162834464 -682170625 988545579 -302294848 987554331\n') == '2193141223\n'
    assert solve('9\n286474128 -767346318 14465977 -736068092 594841463 -281215614 214724210 -313802706 43797330\n') == '2706760804\n'
    assert solve('7\n213355364 -590592593 612704999 -815987534 258354219 -775864708 710460979\n') == '2369424482\n'
    assert solve('10\n72 -97 -65 75 104 -26 42 37 -78 36\n') == '580\n'
    assert solve('10\n68 24 15 -33 92 -67 41 48 -3 102\n') == '493\n'
    assert solve('10\n-107 -22 25 -43 48 62 -2 -69 0 -66\n') == '444\n'
    print('OK')

if __name__ == '__main__':
    main()
