method {:test} Test1() {
    var result := solve("6\n1 7 -7 3 -1 -3\n");
    expect result == "1\n6\n";
}

method {:test} Test2() {
    var result := solve("8\n1 -1 1 2 -1 -2 3 -3\n");
    expect result == "3\n2 4 2\n";
}

method {:test} Test3() {
    var result := solve("6\n2 5 -5 5 -5 -2\n");
    expect result == "-1\n";
}

method {:test} Test4() {
    var result := solve("3\n-8 1 1\n");
    expect result == "-1\n";
}

method {:test} Test5() {
    var result := solve("4\n1 -1 2 3\n");
    expect result == "-1\n";
}

method {:test} Test6() {
    var result := solve("1\n-7\n");
    expect result == "-1\n";
}

method {:test} Test7() {
    var result := solve("2\n-3 5\n");
    expect result == "-1\n";
}

method {:test} Test8() {
    var result := solve("2\n100000 -100000\n");
    expect result == "1\n2\n";
}

method {:test} Test9() {
    var result := solve("20\n384933 946658 407136 242739 -242739 -407136 -946658 -384933 384933 -384933 319281 407136 804861 -407136 415987 946658 -946658 -415987 -804861 -319281\n");
    expect result == "3\n8 2 10\n";
}

method {:test} Test10() {
    var result := solve("4\n1 -1 -3 5\n");
    expect result == "-1\n";
}

method {:test} Test11() {
    var result := solve("4\n1 -3 5 -1\n");
    expect result == "-1\n";
}

method {:test} Test12() {
    var result := solve("2\n-4 4\n");
    expect result == "-1\n";
}

method {:test} Test13() {
    var result := solve("4\n1 -1 -4 4\n");
    expect result == "-1\n";
}

method {:test} Test14() {
    var result := solve("4\n1 -4 4 -1\n");
    expect result == "-1\n";
}

method {:test} Test15() {
    var result := solve("6\n1 -1 2 1 -1 -2\n");
    expect result == "2\n2 4\n";
}

method {:test} Test16() {
    var result := solve("3\n1 1 -1\n");
    expect result == "-1\n";
}

method {:test} Test17() {
    var result := solve("4\n1 2 -2 -2\n");
    expect result == "-1\n";
}

method {:test} Test18() {
    var result := solve("4\n2 3 -1 -4\n");
    expect result == "-1\n";
}

method {:test} Test19() {
    var result := solve("2\n1 -3\n");
    expect result == "-1\n";
}

method {:test} Test20() {
    var result := solve("4\n1 2 -1 -1\n");
    expect result == "-1\n";
}