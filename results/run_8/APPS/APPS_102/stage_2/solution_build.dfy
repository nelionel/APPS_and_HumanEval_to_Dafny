method solve(input: string) returns (result: string)
  requires |input| >= 2
  requires input[|input|-1] == '\n'
  requires forall i :: 0 <= i < |input|-1 ==> '0' <= input[i] <= '9'
  requires |input| <= 3  // at most 2 digits + newline
  ensures |result| > 0
  ensures result[|result|-1] == '\n'
  ensures forall c :: c in result ==> (('a' <= c <= 'z') || c == '-' || c == '\n')
  ensures (input == "0\n" ==> result == "zero\n") &&
          (input == "1\n" ==> result == "one\n") &&
          (input == "2\n" ==> result == "two\n") &&
          (input == "3\n" ==> result == "three\n") &&
          (input == "4\n" ==> result == "four\n") &&
          (input == "5\n" ==> result == "five\n") &&
          (input == "6\n" ==> result == "six\n") &&
          (input == "7\n" ==> result == "seven\n") &&
          (input == "8\n" ==> result == "eight\n") &&
          (input == "9\n" ==> result == "nine\n") &&
          (input == "10\n" ==> result == "ten\n") &&
          (input == "11\n" ==> result == "eleven\n") &&
          (input == "12\n" ==> result == "twelve\n") &&
          (input == "13\n" ==> result == "thirteen\n") &&
          (input == "14\n" ==> result == "fourteen\n") &&
          (input == "15\n" ==> result == "fifteen\n") &&
          (input == "16\n" ==> result == "sixteen\n") &&
          (input == "17\n" ==> result == "seventeen\n") &&
          (input == "18\n" ==> result == "eighteen\n") &&
          (input == "19\n" ==> result == "nineteen\n") &&
          (input == "20\n" ==> result == "twenty\n") &&
          (input == "21\n" ==> result == "twenty-one\n") &&
          (input == "22\n" ==> result == "twenty-two\n") &&
          (input == "23\n" ==> result == "twenty-three\n") &&
          (input == "24\n" ==> result == "twenty-four\n") &&
          (input == "25\n" ==> result == "twenty-five\n") &&
          (input == "26\n" ==> result == "twenty-six\n") &&
          (input == "27\n" ==> result == "twenty-seven\n") &&
          (input == "28\n" ==> result == "twenty-eight\n") &&
          (input == "29\n" ==> result == "twenty-nine\n") &&
          (input == "30\n" ==> result == "thirty\n