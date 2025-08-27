import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('3 2\nab\nac\ncd\n1 2\n') == 'Yes\na?\n'
    assert solve('5 3\ntest\ntezt\ntest.\n.est\ntes.\n1 4 5\n') == 'Yes\n?es?\n'
    assert solve('4 4\na\nb\nc\ndd\n1 2 3 4\n') == 'No\n'
    assert solve('6 3\n.svn\n.git\n....\n...\n..\n.\n1 2 3\n') == 'Yes\n.???\n'
    assert solve('4 2\n.b\n.c\ndbt\ne.\n2 4\n') == 'No\n'
    assert solve('27 27\na\nb\nc\nd\ne\nf\ng\nh\ni\nj\nk\nl\nm\nn\no\np\nq\nr\ns\nt\nu\nv\nw\nx\ny\nz\n.\n1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27\n') == 'Yes\n?\n'
    assert solve('27 26\na\nb\nc\nd\nee\nf\ng\nh\ni\nj\nk\nl\nm\nn\no\np\nq\nr\ns\nt\nu\nv\nw\nx\ny\nz\n.\n1 2 3 4 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27\n') == 'Yes\n?\n'
    assert solve('27 26\na\nb\nc\nd\ne\nf\ng\nh\ni\nj\nkq\nl\nm\nn\no\np\nq\nr\ns\nt\nu\nv\nw\nx\ny\nz\n.\n1 2 3 4 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27\n') == 'No\n'
    assert solve('1 1\nuevim.mrr\n1\n') == 'Yes\nuevim.mrr\n'
    assert solve('2 1\nkbfyvezmy\nsbfammwcy\n1\n') == 'Yes\nkbfyvezmy\n'
    assert solve('5 3\nlmljeqklg\nlclydkkxj\nuylscbk.g\neplpqakme\nablibhkfg\n1 3 5\n') == 'Yes\n??l???k?g\n'
    assert solve('5 4\nabacaba\naaaaaaa\naaaaaab\naaaaaac\naaaaaad\n2 3 4 5\n') == 'Yes\naaaaaa?\n'
    assert solve('5 4\nabacaba\naaaaaaa\nbaaaaab\ncaaaaac\ndaaaaad\n2 3 4 5\n') == 'Yes\n?aaaaa?\n'
    assert solve('5 5\nabacaba\naaaaaaa\nbaaaaab\ncaaaaac\ndaaaaad\n1 2 3 4 5\n') == 'Yes\n??a?a??\n'
    assert solve('5 3\nabacaba\naaaaaaa\nbaaaaab\ncaaaaac\ndaaaaad\n2 3 4\n') == 'No\n'
    assert solve('5 4\naaaaaaa\nbaaaaab\ncaaaaac\ndaaaaad\nabacaba\n1 2 3 4\n') == 'Yes\n?aaaaa?\n'
    assert solve('5 3\naaaaaaaaaa\nbbbbbbbbbb\ncccccccccc\ndddddddddd\neeeeeeeeee\n1 3 5\n') == 'No\n'
    assert solve('5 4\naaaaaaaaaa\nbbbbbbbbbb\ncccccccccc\ndddddddddd\neeeeeeeeee\n1 3 4 5\n') == 'No\n'
    assert solve('5 5\naaaaaaaaaa\nbbbbbbbbbb\ncccccccccc\ndddddddddd\neeeeeeeeee\n1 2 3 4 5\n') == 'Yes\n??????????\n'
    assert solve('5 4\naaaaaaaaaa\nbbbbbbbbbb\ncccccccccc\ndddddddddd\neeeeeeeee\n1 2 3 4\n') == 'Yes\n??????????\n'
    print('OK')

if __name__ == '__main__':
    main()
