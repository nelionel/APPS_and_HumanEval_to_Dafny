method {:test} Test1()
{
    var result := solve("100\n");
    expect result == "99\n";
}

method {:test} Test2()
{
    var result := solve("48\n");
    expect result == "48\n";
}

method {:test} Test3()
{
    var result := solve("521\n");
    expect result == "499\n";
}

method {:test} Test4()
{
    var result := solve("1\n");
    expect result == "1\n";
}

method {:test} Test5()
{
    var result := solve("2\n");
    expect result == "2\n";
}

method {:test} Test6()
{
    var result := solve("3\n");
    expect result == "3\n";
}

method {:test} Test7()
{
    var result := solve("39188\n");
    expect result == "38999\n";
}

method {:test} Test8()
{
    var result := solve("5\n");
    expect result == "5\n";
}

method {:test} Test9()
{
    var result := solve("6\n");
    expect result == "6\n";
}

method {:test} Test10()
{
    var result := solve("7\n");
    expect result == "7\n";
}

method {:test} Test11()
{
    var result := solve("8\n");
    expect result == "8\n";
}

method {:test} Test12()
{
    var result := solve("9\n");
    expect result == "9\n";
}

method {:test} Test13()
{
    var result := solve("10\n");
    expect result == "9\n";
}

method {:test} Test14()
{
    var result := solve("59999154\n");
    expect result == "59998999\n";
}

method {:test} Test15()
{
    var result := solve("1000\n");
    expect result == "999\n";
}

method {:test} Test16()
{
    var result := solve("10000\n");
    expect result == "9999\n";
}

method {:test} Test17()
{
    var result := solve("100000\n");
    expect result == "99999\n";
}

method {:test} Test18()
{
    var result := solve("1000000\n");
    expect result == "999999\n";
}

method {:test} Test19()
{
    var result := solve("10000000\n");
    expect result == "9999999\n";
}

method {:test} Test20()
{
    var result := solve("100000000\n");
    expect result == "99999999\n";
}