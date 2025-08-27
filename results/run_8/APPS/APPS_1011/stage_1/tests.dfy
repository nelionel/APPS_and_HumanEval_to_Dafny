method {:test} Test1() {
    var result := solve("3\n1 2 3\n2\n5 6\n");
    expect result == "9:6\n";
}

method {:test} Test2() {
    var result := solve("5\n6 7 8 9 10\n5\n1 2 3 4 5\n");
    expect result == "15:10\n";
}

method {:test} Test3() {
    var result := solve("5\n1 2 3 4 5\n5\n6 7 8 9 10\n");
    expect result == "15:15\n";
}

method {:test} Test4() {
    var result := solve("3\n1 2 3\n3\n6 4 5\n");
    expect result == "9:9\n";
}

method {:test} Test5() {
    var result := solve("10\n1 2 3 4 5 6 7 8 9 10\n1\n11\n");
    expect result == "30:3\n";
}

method {:test} Test6() {
    var result := solve("10\n1 2 3 4 5 6 7 8 9 11\n1\n10\n");
    expect result == "30:3\n";
}

method {:test} Test7() {
    var result := solve("3\n1 2 3\n3\n1 2 3\n");
    expect result == "9:9\n";
}

method {:test} Test8() {
    var result := solve("3\n1 2 3\n3\n3 4 5\n");
    expect result == "9:9\n";
}

method {:test} Test9() {
    var result := solve("4\n2 5 3 2\n4\n1 5 6 2\n");
    expect result == "12:11\n";
}

method {:test} Test10() {
    var result := solve("2\n3 3\n3\n1 3 3\n");
    expect result == "6:8\n";
}

method {:test} Test11() {
    var result := solve("3\n1 1 1\n4\n1 3 1 1\n");
    expect result == "6:8\n";
}

method {:test} Test12() {
    var result := solve("4\n4 2 1 1\n4\n3 2 2 2\n");
    expect result == "9:8\n";
}

method {:test} Test13() {
    var result := solve("3\n3 9 4\n2\n10 1\n");
    expect result == "9:5\n";
}

method {:test} Test14() {
    var result := solve("14\n4336 24047 24846 25681 28597 30057 32421 34446 48670 67750 68185 69661 85721 89013\n30\n8751 10576 14401 22336 22689 35505 38649 43073 43176 44359 44777 50210 50408 51361 53181 60095 65554 68201 68285 68801 72501 75881 80251 80509 83306 93167 95365 95545 97201 97731\n");
    expect result == "28:60\n";
}

method {:test} Test15() {
    var result := solve("1\n1\n2\n1 2\n");
    expect result == "2:4\n";
}

method {:test} Test16() {
    var result := solve("18\n450 3726 12063 27630 29689 30626 33937 35015 45951 46217 53004 59541 75551 75836 78996 81297 93876 96211\n47\n3393 5779 6596 7935 9549 10330 11145 13121 14801 15578 24104 24125 25871 31280 35036 38969 40077 41342 42708 46033 47491 48451 49152 51905 55002 55689 56565 57901 59481 60017 66075 67081 68397 71122 74961 78501 84098 87083 87893 89281 89739 90321 92046 95821 96717 96921 96951\n");
    expect result == "36:94\n";
}

method {:test} Test17() {
    var result := solve("3\n3 3 4\n6\n2 2 3 3 3 3\n");
    expect result == "7:12\n";
}

method {:test} Test18() {
    var result := solve("3\n2 2 2\n3\n1 1 1\n");
    expect result == "9:6\n";
}

method {:test} Test19() {
    var result := solve("2\n2 2\n2\n2 2\n");
    expect result == "6:6\n";
}

method {:test} Test20() {
    var result := solve("1\n7\n6\n6 7 8 9 10 11\n");
    expect result == "2:12\n";
}