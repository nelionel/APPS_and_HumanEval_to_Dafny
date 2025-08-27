import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3\na\nb\na\n') == '3\n'
    assert solve('2\nbnn\na\n') == '1\n'
    assert solve('6\nw\ng\nc\nj\ny\nf\n') == '1\n'
    assert solve('5\nm\ng\nu\nt\ntttt\n') == '9\n'
    assert solve('4\nr\no\nw\nwwwwwwwwww\n') == '21\n'
    assert solve('4\nvr\nhp\nl\nllbn\n') == '3\n'
    assert solve('9\nlfpgbnlzyn\nc\ns\nw\nr\nm\nq\ny\nyinfblfcdhidphyfvgkxyuwomahiibbhnigdslsguhjkplibnhhrshtekwgefxeugyyyyy\n') == '7\n'
    assert solve('3\nj\nk\nkkailgwqnxtdsttkkkkkkk\n') == '10\n'
    assert solve('2\nn\nnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnnn\n') == '93\n'
    assert solve('2\nzxwp\nppppctfisvflhtjggg\n') == '5\n'
    assert solve('6\nu\np\nm\nz\nv\nvv\n') == '5\n'
    assert solve('3\nlt\nen\neeeeeeeeee\n') == '21\n'
    assert solve('4\no\nyhnx\ne\nennn\n') == '4\n'
    assert solve('6\nnf\nysvchtjkfgsbyfzxjaykey\nadvqnf\nwl\npi\nppppfvvmaebvhkoagppppp\n') == '10\n'
    assert solve('4\nqe\nnd\niqryhukieskfvaeettersinksrmazelxtgvartuz\nvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv\n') == '541\n'
    assert solve('10\nj\ndyfu\nudzj\nwwow\nxtnw\nf\nc\nq\no\ngggg\n') == '4\n'
    print('OK')

if __name__ == '__main__':
    main()
