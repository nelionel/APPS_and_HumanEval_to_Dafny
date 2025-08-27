import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('aaab\n2\naa 0 0\naab 1 1\n') == '3\n'
    assert solve('ltntlnen\n3\nn 0 0\nttlneenl 1 4\nlelllt 1 1\n') == '2\n'
    assert solve('a\n0\n') == '1\n'
    assert solve('nysnvneyavzcebsbsvrsbcvzsrcr\n5\nycaa 1 3\nzsayyyvseccsbcbvzrr 5 16\nznz 1 3\nbvnzrccvcb 4 7\nseznebzeevvrncccaabsbny 17 21\n') == '0\n'
    assert solve('oaoaa\n1\noaooaoooooaaaaaaaoooaao 2 18\n') == '7\n'
    assert solve('aaajiajqjvehgzqjssaebbqzhggehreiihhrjeehzeaeiiigavjsqbszghavijavqszgbjhjzvvjqhvqvrhehhjjbsezsbraiiabrzvgvzvhrisjzhehaqehqerrvieseheavbigihahbqv\n0\n') == '10115\n'
    print('OK')

if __name__ == '__main__':
    main()
