method {:test} Test1()
{
    var result := solve("3\naa\nabacaba\nxdd\n");
    expect result == "-1\naaaabbc\nddx\n";
}

method {:test} Test2()
{
    var result := solve("100\naa\nb\ncbc\nc\nbab\nc\nbdb\ndd\nhfh\nebe\nb\nf\ngg\na\nm\nkkk\nqq\ni\noo\nss\ntt\nere\njgj\nqiq\nkk\nn\naaa\nb\naa\nb\nc\na\nf\ne\na\naa\nff\ne\na\nafa\no\nmom\nqq\nf\niii\nh\njj\njj\nkgk\nbb\nhih\nj\na\naaa\nbb\nbab\ne\naa\nd\nb\nfdf\nibi\nbb\nfhf\ncc\nf\ngig\nene\nbob\na\nrcr\ndd\nb\nvv\nl\nbb\nrr\njj\naa\nbab\naba\naa\ncbc\naa\ncec\nff\nici\naa\ndd\nglg\naha\nll\ngg\np\nll\nhh\nsls\nnon\nmm\noho\n");
    expect result == "-1\n-1\nbcc\n-1\nabb\n-1\nbbd\n-1\nfhh\nbee\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\neer\ngjj\niqq\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\naaf\n-1\nmmo\n-1\n-1\n-1\n-1\n-1\n-1\ngkk\n-1\nhhi\n-1\n-1\n-1\n-1\nabb\n-1\n-1\n-1\n-1\ndff\nbii\n-1\nffh\n-1\n-1\nggi\neen\nbbo\n-1\ncrr\n-1\n-1\n-1\n-1\n-1\n-1\n-1\n-1\nabb\naab\n-1\nbcc\n-1\ncce\n-1\ncii\n-1\n-1\nggl\naah\n-1\n-1\n-1\n-1\n-1\nlss\nnno\n-1\nhoo\n";
}

method {:test} Test3()
{
    var result := solve("1\naabb\n");
    expect result == "aabb\n";
}

method {:test} Test4()
{
    var result := solve("1\nab\n");
    expect result == "ab\n";
}

method {:test} Test5()
{
    var result := solve("3\nab\na\nab\n");
    expect result == "ab\n-1\nab\n";
}

method {:test} Test6()
{
    var result := solve("1\nak\n");
    expect result == "ak\n";
}

method {:test} Test7()
{
    var result := solve("1\ncbacba\n");
    expect result == "aabbcc\n";
}

method {:test} Test8()
{
    var result := solve("1\nabb\n");
    expect result == "abb\n";
}

method {:test} Test9()
{
    var result := solve("1\nddx\n");
    expect result == "ddx\n";
}

method {:test} Test10()
{
    var result := solve("1\nxy\n");
    expect result == "xy\n";
}

method {:test} Test11()
{
    var result := solve("1\naab\n");
    expect result == "aab\n";
}

method {:test} Test12()
{
    var result := solve("1\nabc\n");
    expect result == "abc\n";
}

method {:test} Test13()
{
    var result := solve("1\naad\n");
    expect result == "aad\n";
}

method {:test} Test14()
{
    var result := solve("1\naaxx\n");
    expect result == "aaxx\n";
}

method {:test} Test15()
{
    var result := solve("1\naabbcc\n");
    expect result == "aabbcc\n";
}

method {:test} Test16()
{
    var result := solve("1\nyyz\n");
    expect result == "yyz\n";
}

method {:test} Test17()
{
    var result := solve("1\naaabb\n");
    expect result == "aaabb\n";
}

method {:test} Test18()
{
    var result := solve("1\nabbabab\n");
    expect result == "aaabbbb\n";
}

method {:test} Test19()
{
    var result := solve("1\naaab\n");
    expect result == "aaab\n";
}

method {:test} Test20()
{
    var result := solve("1\naax\n");
    expect result == "aax\n";
}