method {:test} test1()
{
    var result := solve("3\n3 3 3\n");
    expect result == "2\n";
}

method {:test} test2()
{
    var result := solve("5\n5 4 5 4 4\n");
    expect result == "5\n";
}

method {:test} test3()
{
    var result := solve("28\n2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033 2033\n");
    expect result == "1\n";
}

method {:test} test4()
{
    var result := solve("7\n10 10 10 10 10 10 10\n");
    expect result == "1\n";
}

method {:test} test5()
{
    var result := solve("28\n1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000 1000\n");
    expect result == "1\n";
}

method {:test} test6()
{
    var result := solve("21\n996 995 996 996 996 996 995 996 996 995 996 996 995 996 995 995 995 995 996 996 996\n");
    expect result == "2\n";
}

method {:test} test7()
{
    var result := solve("28\n2033 2033 2034 2033 2034 2034 2033 2034 2033 2034 2033 2034 2034 2033 2033 2034 2034 2033 2034 2034 2034 2033 2034 2033 2034 2034 2034 2034\n");
    expect result == "1\n";
}

method {:test} test8()
{
    var result := solve("1\n1\n");
    expect result == "1\n";
}

method {:test} test9()
{
    var result := solve("1\n2\n");
    expect result == "1\n";
}

method {:test} test10()
{
    var result := solve("1\n1123\n");
    expect result == "1\n";
}

method {:test} test11()
{
    var result := solve("1\n1000000000\n");
    expect result == "1\n";
}

method {:test} test12()
{
    var result := solve("2\n1000000000 1000000000\n");
    expect result == "2\n";
}

method {:test} test13()
{
    var result := solve("2\n999999999 999999999\n");
    expect result == "1\n";
}

method {:test} test14()
{
    var result := solve("3\n1000000000 1000000000 1000000000\n");
    expect result == "2\n";
}

method {:test} test15()
{
    var result := solve("3\n999999999 1000000000 1000000000\n");
    expect result == "1\n";
}

method {:test} test16()
{
    var result := solve("4\n1000000000 1000000000 1000000000 1000000000\n");
    expect result == "1\n";
}

method {:test} test17()
{
    var result := solve("4\n999999999 999999999 999999999 999999999\n");
    expect result == "1\n";
}

method {:test} test18()
{
    var result := solve("5\n1000000000 1000000000 1000000000 1000000000 1000000000\n");
    expect result == "1\n";
}

method {:test} test19()
{
    var result := solve("5\n999999999 1000000000 999999999 1000000000 999999999\n");
    expect result == "1\n";
}

method {:test} test20()
{
    var result := solve("6\n1000000000 1000000000 1000000000 1000000000 1000000000 1000000000\n");
    expect result == "4\n";
}