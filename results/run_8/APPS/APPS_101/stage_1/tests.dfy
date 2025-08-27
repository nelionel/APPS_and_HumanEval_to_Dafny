method {:test} Test1() {
    var result := solve("7\n2\n3\n");
    expect result == "YES\n2 1\n";
}

method {:test} Test2() {
    var result := solve("100\n25\n10\n");
    expect result == "YES\n0 10\n";
}

method {:test} Test3() {
    var result := solve("15\n4\n8\n");
    expect result == "NO\n";
}

method {:test} Test4() {
    var result := solve("9960594\n2551\n2557\n");
    expect result == "YES\n1951 1949\n";
}

method {:test} Test5() {
    var result := solve("10000000\n1\n1\n");
    expect result == "YES\n0 10000000\n";
}

method {:test} Test6() {
    var result := solve("9999999\n9999\n9999\n");
    expect result == "NO\n";
}

method {:test} Test7() {
    var result := solve("9963629\n2591\n2593\n");
    expect result == "YES\n635 3208\n";
}

method {:test} Test8() {
    var result := solve("1\n7\n8\n");
    expect result == "NO\n";
}

method {:test} Test9() {
    var result := solve("9963630\n2591\n2593\n");
    expect result == "YES\n1931 1913\n";
}

method {:test} Test10() {
    var result := solve("7516066\n1601\n4793\n");
    expect result == "YES\n4027 223\n";
}

method {:test} Test11() {
    var result := solve("6509546\n1607\n6221\n");
    expect result == "YES\n617 887\n";
}

method {:test} Test12() {
    var result := solve("2756250\n8783\n29\n");
    expect result == "YES\n21 88683\n";
}

method {:test} Test13() {
    var result := solve("7817510\n2377\n743\n");
    expect result == "YES\n560 8730\n";
}

method {:test} Test14() {
    var result := solve("6087210\n1583\n1997\n");
    expect result == "YES\n1070 2200\n";
}

method {:test} Test15() {
    var result := solve("4\n2\n2\n");
    expect result == "YES\n0 2\n";
}

method {:test} Test16() {
    var result := solve("7996960\n4457\n5387\n");
    expect result == "YES\n727 883\n";
}

method {:test} Test17() {
    var result := solve("7988988\n4021\n3169\n");
    expect result == "YES\n1789 251\n";
}

method {:test} Test18() {
    var result := solve("4608528\n9059\n977\n");
    expect result == "YES\n349 1481\n";
}

method {:test} Test19() {
    var result := solve("8069102\n2789\n47\n");
    expect result == "YES\n3 171505\n";
}

method {:test} Test20() {
    var result := solve("3936174\n4783\n13\n");
    expect result == "YES\n5 300943\n";
}