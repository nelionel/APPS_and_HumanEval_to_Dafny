import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 3\nabc\n') == 'aca\n'
    assert solve('3 2\nabc\n') == 'ac\n'
    assert solve('3 3\nayy\n') == 'yaa\n'
    assert solve('2 3\nba\n') == 'baa\n'
    assert solve('1 3\nf\n') == 'fff\n'
    assert solve('3 1\nazz\n') == 'z\n'
    assert solve('3 3\nzbf\n') == 'zbz\n'
    assert solve('2 3\ngi\n') == 'gig\n'
    assert solve('3 2\nyzy\n') == 'zy\n'
    assert solve('5 10\nkekff\n') == 'kekffeeeee\n'
    assert solve('10 5\nhqqqqcdddb\n') == 'qbbbb\n'
    assert solve('10 10\nmrfkcsxcuj\n') == 'mrfkcsxcuk\n'
    assert solve('10 3\nggjnohlepu\n') == 'ggl\n'
    assert solve('8 9\npppppppp\n') == 'ppppppppp\n'
    assert solve('10 7\nffffffffyf\n') == 'ffffffy\n'
    assert solve('10 2\nkmiejhcimj\n') == 'mc\n'
    assert solve('10 1\ngiwekrmngf\n') == 'i\n'
    assert solve('8 8\nlolololo\n') == 'lololool\n'
    assert solve('10 9\nbcegikmyyy\n') == 'bcegikybb\n'
    print('OK')

if __name__ == '__main__':
    main()
