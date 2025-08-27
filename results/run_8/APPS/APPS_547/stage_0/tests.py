import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\ncba\nabc\nbb1\nabC\nABC\nabc\n') == '1 15\n'
    assert solve('4 100\n11\n22\n1\n2\n22\n') == '3 4\n'
    assert solve('1 1\na1\na1\n') == '1 1\n'
    assert solve('1 100\na1\na1\n') == '1 1\n'
    assert solve('2 1\nabc\nAbc\nAbc\n') == '1 7\n'
    assert solve('2 2\nabc\nAbc\nabc\n') == '1 2\n'
    assert solve('2 1\nab\nabc\nab\n') == '1 1\n'
    assert solve('2 2\nab\nabc\nab\n') == '1 1\n'
    assert solve('2 1\nab\nabc\nabc\n') == '7 7\n'
    assert solve('2 2\nab\nabc\nabc\n') == '2 2\n'
    assert solve('10 3\nOIbV1igi\no\nZS\nQM\n9woLzI\nWreboD\nQ7yl\nA5Rb\nS9Lno72TkP\nfT97o\no\n') == '1 1\n'
    assert solve('10 3\nHJZNMsT\nLaPcH2C\nlrhqIO\n9cxw\noTC1XwjW\nGHL9Ul6\nUyIs\nPuzwgR4ZKa\nyIByoKR5\nd3QA\nPuzwgR4ZKa\n') == '25 25\n'
    assert solve('20 5\nvSyC787KlIL8kZ2Uv5sw\nWKWOP\n7i8J3E8EByIq\nNW2VyGweL\nmyR2sRNu\nmXusPP0\nf4jgGxra\n4wHRzRhOCpEt\npPz9kybGb\nOtSpePCRoG5nkjZ2VxRy\nwHYsSttWbJkg\nKBOP9\nQfiOiFyHPPsw3GHo8J8\nxB8\nqCpehZEeEhdq\niOLjICK6\nQ91\nHmCsfMGTFKoFFnv238c\nJKjhg\ngkEUh\nKBOP9\n') == '3 11\n'
    assert solve('15 2\nw6S9WyU\nMVh\nkgUhQHW\nhGQNOF\nUuym\n7rGQA\nBM8vLPRB\n9E\nDs32U\no\nz1aV2C5T\n8\nzSXjrqQ\n1FO\n3kIt\nBM8vLPRB\n') == '44 50\n'
    assert solve('20 2\ni\n5Rp6\nE4vsr\nSY\nORXx\nh13C\nk6tzC\ne\nN\nKQf4C\nWZcdL\ndiA3v\n0InQT\nuJkAr\nGCamp\nBuIRd\nY\nM\nxZYx7\n0a5A\nWZcdL\n') == '36 65\n'
    assert solve('20 2\naWLQ6\nSgQ9r\nHcPdj\n2BNaO\n3TjNb\nnvwFM\nqsKt7\nFnb6N\nLoc0p\njxuLq\nBKAjf\nEKgZB\nBfOSa\nsMIvr\nuIWcR\nIura3\nLAqSf\ntXq3G\n8rQ8I\n8otAO\nsMIvr\n') == '1 65\n'
    assert solve('20 15\n0ZpQugVlN7\nm0SlKGnohN\nRFXTqhNGcn\n1qm2ZbB\nQXtJWdf78P\nbc2vH\nP21dty2Z1P\nm2c71LFhCk\n23EuP1Dvh3\nanwri5RhQN\n55v6HYv288\n1u5uKOjM5r\n6vg0GC1\nDAPYiA3ns1\nUZaaJ3Gmnk\nwB44x7V4Zi\n4hgB2oyU8P\npYFQpy8gGK\ndbz\nBv\n55v6HYv288\n') == '6 25\n'
    assert solve('3 1\na\nb\naa\naa\n') == '13 13\n'
    assert solve('6 3\nab\nac\nad\nabc\nabd\nabe\nabc\n') == '9 11\n'
    assert solve('4 2\n1\n2\n11\n22\n22\n') == '8 9\n'
    print('OK')

if __name__ == '__main__':
    main()
