import importlib

def main():
    mod = importlib.import_module('solution')
    solve = getattr(mod, 'solve', None)
    assert callable(solve), 'solution.solve(stdin_input) not found' 
    assert solve('5\nthreehorses\ngoodsubstrings\nsecret\nprimematrix\nbeautifulyear\n') == 'j\n'
    assert solve('4\naa\nbdefghijklmn\nopqrstuvwxyz\nc\n') == 'ab\n'
    assert solve('1\na\n') == 'b\n'
    assert solve('1\nb\n') == 'a\n'
    assert solve('1\nz\n') == 'a\n'
    assert solve('5\nsplt\nohqykk\nxqpz\nknojbur\npmfm\n') == 'a\n'
    assert solve('2\nrxscdzkkezud\nwjehahqgouqvjienq\n') == 'b\n'
    assert solve('2\nxlaxwpjabtpwddc\ntxwdjmohrrszorrnomc\n') == 'e\n'
    assert solve('1\nepkotfpkkrhhmuipmtdk\n') == 'a\n'
    assert solve('2\nhk\nobsp\n') == 'a\n'
    assert solve('3\nrjnflsbpxqivrcdjptj\nvpojopbwbwbswdu\nrydkiwnugwddcgcrng\n') == 'a\n'
    assert solve('10\nkpmwcdoysw\ngtpr\nkuzoxmiixxbl\ncrgqtuo\njhbplhpklrgwnaugdf\nzuxdaat\naycv\nqwghrkqwkobrgevsjrk\ntdxgc\nlxyzgcmbzulcst\n') == 'ab\n'
    assert solve('30\ne\nx\nitaubd\nxcn\nv\nx\ni\nci\naqs\nzbi\nq\ncvdu\na\njos\nqy\nfjf\nnayke\nge\ns\nq\nqwad\ngvz\no\nubn\nnzoc\nh\nwnjwjrf\nt\nbq\nbw\n') == 'l\n'
    assert solve('30\nb\nu\np\nn\nf\nm\nt\ni\nj\nk\np\nh\na\nc\nw\nz\nz\np\nt\nd\no\nw\nu\nq\nl\ny\ni\no\na\nu\n') == 'e\n'
    assert solve('5\nojdfhi\nabcdefghijklmnopqrst\nuvwxyz\nddfhdfhlasjt\nqqq\n') == 'aa\n'
    assert solve('5\ndfijdfhi\nabcdefghijklmnopqrst\nuvwxy\nkopsdfgiopjipw\njty\n') == 'z\n'
    assert solve('5\nzzxpfk\nabcdefghijklmnopqrst\nuvwxz\nsrgkjaskldfkln\nvgnsdfdgfh\n') == 'y\n'
    print('OK')

if __name__ == '__main__':
    main()
