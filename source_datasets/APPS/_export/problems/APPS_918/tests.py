import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5 2\nIvanov 1 763\nAndreev 2 800\nPetrov 1 595\nSidorov 1 790\nSemenov 2 503\n') == 'Sidorov Ivanov\nAndreev Semenov\n'
    assert solve('5 2\nIvanov 1 800\nAndreev 2 763\nPetrov 1 800\nSidorov 1 800\nSemenov 2 503\n') == '?\nAndreev Semenov\n'
    assert solve('10 2\nSHiBIEz 2 628\nXxwaAxB 1 190\nXwR 2 290\nRKjOf 2 551\nTUP 1 333\nFarsFvyH 1 208\nCGDYnq 1 482\nqaM 2 267\nVfiLunRz 1 416\nuVMHLk 2 754\n') == 'CGDYnq VfiLunRz\nuVMHLk SHiBIEz\n'
    assert solve('10 3\nfeDtYWSlR 2 361\nZEtQAWn 3 208\nE 2 564\noSXtUXr 3 750\nP 3 520\nPhYCykFvA 2 487\nvMQ 1 797\nZtE 1 141\nlrELK 1 736\nab 2 6\n') == 'vMQ lrELK\nE PhYCykFvA\noSXtUXr P\n'
    assert solve('10 4\nigtVqPgoW 3 24\nuc 1 381\nOxmovZAv 4 727\nxyRAaAk 2 378\nvYCV 4 67\nuf 2 478\nDawOytiYiH 2 775\nRS 1 374\npLhTehhjA 2 38\nYkWfb 3 595\n') == 'uc RS\nDawOytiYiH uf\nYkWfb igtVqPgoW\nOxmovZAv vYCV\n'
    assert solve('2 1\nOAELh 1 733\nbFGs 1 270\n') == 'OAELh bFGs\n'
    assert solve('3 1\nzD 1 148\nYwUMpKZREJ 1 753\nBJOy 1 30\n') == 'YwUMpKZREJ zD\n'
    assert solve('3 1\na 1 2\nb 1 2\nc 1 1\n') == 'a b\n'
    assert solve('3 1\nA 1 100\nB 1 200\nC 1 100\n') == '?\n'
    assert solve('4 1\na 1 2\nc 1 3\nd 1 3\nb 1 4\n') == '?\n'
    assert solve('3 1\nA 1 800\nB 1 700\nC 1 700\n') == '?\n'
    assert solve('3 1\nA 1 800\nB 1 800\nC 1 700\n') == 'A B\n'
    assert solve('6 1\nA 1 1\nB 1 1\nC 1 1\nD 1 1\nE 1 2\nF 1 3\n') == 'F E\n'
    assert solve('4 1\na 1 2\nb 1 3\nc 1 3\nd 1 4\n') == '?\n'
    assert solve('4 1\na 1 2\nb 1 1\nc 1 3\nd 1 3\n') == 'c d\n'
    assert solve('3 1\nIvanov 1 800\nAndreev 1 800\nPetrov 1 799\n') == 'Andreev Ivanov\n'
    assert solve('2 1\nA 1 5\nB 1 5\n') == 'A B\n'
    assert solve('5 2\nIvanov 1 763\nAndreev 2 800\nPetrov 1 595\nSidorov 1 790\nSemenov 2 800\n') == 'Sidorov Ivanov\nAndreev Semenov\n'
    assert solve('4 2\nIvanov 1 1\nAndreev 1 1\nPetrov 2 1\nSidorov 2 1\n') == 'Andreev Ivanov\nPetrov Sidorov\n'
    assert solve('2 1\na 1 0\nb 1 0\n') == 'a b\n'
    print('OK')

if __name__ == '__main__':
    main()
