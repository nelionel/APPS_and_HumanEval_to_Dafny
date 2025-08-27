method {:test} Test1()
{
    var result := solve("3 3\n0 0 0\n0 1 0\n0 0 0\n");
    expect result == "4\n";
}

method {:test} Test2()
{
    var result := solve("4 3\n0 0 0\n0 0 1\n1 0 0\n0 0 0\n");
    expect result == "2\n";
}

method {:test} Test3()
{
    var result := solve("50 4\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 1 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n");
    expect result == "4\n";
}

method {:test} Test4()
{
    var result := solve("5 50\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 1\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n");
    expect result == "2\n";
}

method {:test} Test5()
{
    var result := solve("4 32\n0 0 0 0 0 0 0 0 0 0 0 1 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n");
    expect result == "2\n";
}

method {:test} Test6()
{
    var result := solve("7 4\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 0 0 0\n0 1 0 0\n");
    expect result == "2\n";
}

method {:test} Test7()
{
    var result := solve("13 15\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n1 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n");
    expect result == "2\n";
}

method {:test} Test8()
{
    var result := solve("3 3\n0 1 0\n0 0 0\n0 0 0\n");
    expect result == "2\n";
}

method {:test} Test9()
{
    var result := solve("3 3\n0 0 0\n0 0 0\n0 1 0\n");
    expect result == "2\n";
}

method {:test} Test10()
{
    var result := solve("3 3\n0 0 0\n1 0 0\n0 0 0\n");
    expect result == "2\n";
}

method {:test} Test11()
{
    var result := solve("3 3\n0 0 0\n0 0 1\n0 0 0\n");
    expect result == "2\n";
}

method {:test} Test12()
{
    var result := solve("3 4\n0 1 0 0\n0 0 0 0\n0 0 0 0\n");
    expect result == "2\n";
}

method {:test} Test13()
{
    var result := solve("3 5\n0 0 0 0 0\n0 0 0 0 0\n0 0 0 1 0\n");
    expect result == "2\n";
}

method {:test} Test14()
{
    var result := solve("3 5\n0 0 0 0 0\n1 0 0 0 0\n0 0 0 0 0\n");
    expect result == "2\n";
}

method {:test} Test15()
{
    var result := solve("3 5\n0 0 0 0 0\n0 0 0 0 1\n0 0 0 0 0\n");
    expect result == "2\n";
}

method {:test} Test16()
{
    var result := solve("3 5\n0 0 0 0 0\n0 0 1 0 0\n0 0 0 0 0\n");
    expect result == "4\n";
}

method {:test} Test17()
{
    var result := solve("4 3\n0 1 0\n0 0 0\n0 0 0\n0 0 0\n");
    expect result == "2\n";
}

method {:test} Test18()
{
    var result := solve("4 3\n0 0 0\n0 0 0\n0 0 0\n0 1 0\n");
    expect result == "2\n";
}

method {:test} Test19()
{
    var result := solve("5 3\n0 0 0\n0 0 0\n1 0 0\n0 0 0\n0 0 0\n");
    expect result == "2\n";
}

method {:test} Test20()
{
    var result := solve("5 3\n0 0 0\n0 0 1\n0 0 0\n0 0 0\n0 0 0\n");
    expect result == "2\n";
}