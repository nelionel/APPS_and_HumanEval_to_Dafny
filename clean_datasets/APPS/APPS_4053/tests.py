import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nba\na\nabab\na\naba\nbaba\nab\naba\n') == 'SPPSPSPS\n'
    assert solve('3\na\naa\naa\na\n') == 'PPSS\n'
    assert solve('2\na\nc\n') == 'PS\n'
    assert solve('2\nz\nz\n') == 'PS\n'
    assert solve('5\nba\na\nbaba\na\naba\nabab\nab\naba\n') == 'SPSSPPPS\n'
    assert solve('5\nb\nb\nba\nab\nbab\nbab\nabab\nbaba\n') == 'PSPSPSSP\n'
    assert solve('5\nc\ncd\ncdc\ncdcc\nb\ncb\nccb\ndccb\n') == 'PPPPSSSS\n'
    assert solve('3\nba\nab\na\na\n') == 'SPPS\n'
    assert solve('3\na\nb\naa\nab\n') == 'PSPS\n'
    assert solve('3\na\na\nba\nab\n') == 'PSSP\n'
    assert solve('4\nbab\naba\nab\nab\na\nb\n') == 'SPPSPS\n'
    assert solve('5\nabab\nbaba\nb\nb\nbab\nbab\nba\nab\n') == 'SPPSPSPS\n'
    assert solve('4\na\nc\nac\nab\naba\nbac\n') == 'PSSPPS\n'
    assert solve('4\nb\nbb\nbba\nbbb\nba\na\n') == 'PPSPSS\n'
    assert solve('4\nbab\nab\na\nab\naba\nb\n') == 'SPPSPS\n'
    assert solve('3\nb\nb\nab\nba\n') == 'PSSP\n'
    assert solve('4\nzn\nz\nn\nnzn\nzn\nznz\n') == 'PPSSSP\n'
    assert solve('5\nbaba\nabab\na\nab\naba\na\nba\naba\n') == 'SPPPPSSS\n'
    assert solve('5\nba\na\nbaba\nabab\na\naba\nab\naba\n') == 'SPSPSPPS\n'
    assert solve('4\nab\na\nb\nbab\nab\naba\n') == 'PPSSSP\n'
    print('OK')

if __name__ == '__main__':
    main()
