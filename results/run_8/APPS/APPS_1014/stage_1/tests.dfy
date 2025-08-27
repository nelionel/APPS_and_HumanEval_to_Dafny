method {:test} TestSolve2()
{
    var result := solve("2\n");
    expect result == "white\n1 2\n";
}

method {:test} TestSolve3()
{
    var result := solve("3\n");
    expect result == "black\n";
}

method {:test} TestSolve4()
{
    var result := solve("4\n");
    expect result == "white\n1 2\n";
}

method {:test} TestSolve6()
{
    var result := solve("6\n");
    expect result == "white\n1 2\n";
}

method {:test} TestSolve10()
{
    var result := solve("10\n");
    expect result == "white\n1 2\n";
}

method {:test} TestSolve16()
{
    var result := solve("16\n");
    expect result == "white\n1 2\n";
}

method {:test} TestSolve100()
{
    var result := solve("100\n");
    expect result == "white\n1 2\n";
}

method {:test} TestSolve10006()
{
    var result := solve("10006\n");
    expect result == "white\n1 2\n";
}

method {:test} TestSolve99966246()
{
    var result := solve("99966246\n");
    expect result == "white\n1 2\n";
}

method {:test} TestSolve1000000000()
{
    var result := solve("1000000000\n");
    expect result == "white\n1 2\n";
}

method {:test} TestSolve999999999()
{
    var result := solve("999999999\n");
    expect result == "black\n";
}

method {:test} TestSolve999999997()
{
    var result := solve("999999997\n");
    expect result == "black\n";
}

method {:test} TestSolve900001()
{
    var result := solve("900001\n");
    expect result == "black\n";
}

method {:test} TestSolve775681()
{
    var result := solve("775681\n");
    expect result == "black\n";
}

method {:test} TestSolve666666()
{
    var result := solve("666666\n");
    expect result == "white\n1 2\n";
}

method {:test} TestSolve12345()
{
    var result := solve("12345\n");
    expect result == "black\n";
}

method {:test} TestSolve111111()
{
    var result := solve("111111\n");
    expect result == "black\n";
}

method {:test} TestSolve346367()
{
    var result := solve("346367\n");
    expect result == "black\n";
}

method {:test} TestSolve13()
{
    var result := solve("13\n");
    expect result == "black\n";
}

method {:test} TestSolve11()
{
    var result := solve("11\n");
    expect result == "black\n";
}