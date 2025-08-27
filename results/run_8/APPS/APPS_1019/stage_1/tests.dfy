method {:test} Test1() {
    var result := solve("3\n");
    expect result == "1 2\n";
}

method {:test} Test2() {
    var result := solve("4\n");
    expect result == "1 3\n";
}

method {:test} Test3() {
    var result := solve("12\n");
    expect result == "5 7\n";
}

method {:test} Test4() {
    var result := solve("34\n");
    expect result == "15 19\n";
}

method {:test} Test5() {
    var result := solve("13\n");
    expect result == "6 7\n";
}

method {:test} Test6() {
    var result := solve("11\n");
    expect result == "5 6\n";
}

method {:test} Test7() {
    var result := solve("24\n");
    expect result == "11 13\n";
}

method {:test} Test8() {
    var result := solve("17\n");
    expect result == "8 9\n";
}

method {:test} Test9() {
    var result := solve("10\n");
    expect result == "3 7\n";
}

method {:test} Test10() {
    var result := solve("69\n");
    expect result == "34 35\n";
}

method {:test} Test11() {
    var result := solve("100\n");
    expect result == "49 51\n";
}

method {:test} Test12() {
    var result := solve("57\n");
    expect result == "28 29\n";
}

method {:test} Test13() {
    var result := solve("1000\n");
    expect result == "499 501\n";
}

method {:test} Test14() {
    var result := solve("999\n");
    expect result == "499 500\n";
}

method {:test} Test15() {
    var result := solve("998\n");
    expect result == "497 501\n";
}

method {:test} Test16() {
    var result := solve("997\n");
    expect result == "498 499\n";
}

method {:test} Test17() {
    var result := solve("996\n");
    expect result == "497 499\n";
}

method {:test} Test18() {
    var result := solve("995\n");
    expect result == "497 498\n";
}

method {:test} Test19() {
    var result := solve("994\n");
    expect result == "495 499\n";
}

method {:test} Test20() {
    var result := solve("5\n");
    expect result == "2 3\n";
}