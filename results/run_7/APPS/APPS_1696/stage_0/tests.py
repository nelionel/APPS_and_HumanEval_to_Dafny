import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('7 7 3\n1 2\n2 1\n5 5\n') == '3\n'
    assert solve('10 5 1\n3 3\n') == '2\n'
    assert solve('4 5 19\n1 1\n1 2\n1 3\n1 4\n1 5\n2 1\n2 2\n2 3\n2 5\n3 1\n3 2\n3 3\n3 4\n3 5\n4 1\n4 2\n4 3\n4 4\n4 5\n') == '0\n'
    assert solve('5 5 24\n1 2\n1 3\n1 4\n1 5\n2 1\n2 2\n2 3\n2 4\n2 5\n3 1\n3 2\n3 3\n3 4\n3 5\n4 1\n4 2\n4 3\n4 4\n4 5\n5 1\n5 2\n5 3\n5 4\n5 5\n') == '0\n'
    assert solve('10 10 20\n7 5\n4 5\n5 4\n7 4\n1 5\n6 7\n9 5\n8 4\n1 4\n2 10\n3 10\n4 10\n3 6\n5 7\n6 2\n1 1\n10 9\n7 6\n6 4\n8 2\n') == '2\n'
    assert solve('1000 1000 1\n944 844\n') == '500\n'
    assert solve('1000 1000 10\n630 843\n959 696\n75 966\n691 982\n390 44\n863 380\n467 293\n94 96\n415 411\n161 497\n') == '304\n'
    assert solve('1000000 1000000 1\n721767 525996\n') == '500000\n'
    assert solve('1000000000 1000000000 1\n243387905 466399354\n') == '500000000\n'
    assert solve('1000000000 1000000000 10\n946218581 843926244\n730038846 389721428\n400508549 779159281\n631299905 559948749\n352088629 132899572\n391396726 503295408\n57387601 686114055\n298922091 222110600\n523083048 28286278\n587730768 379340837\n') == '313885945\n'
    assert solve('5 1 2\n4 1\n5 1\n') == '1\n'
    assert solve('6 4 3\n5 2\n5 4\n3 3\n') == '2\n'
    assert solve('4 5 4\n1 5\n2 1\n2 3\n4 1\n') == '1\n'
    print('OK')

if __name__ == '__main__':
    main()
