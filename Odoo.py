my_age = 23;
my_wife_age = 19;

text = "Năm nay vợ tôi {1} tuổi. Và tôi {0} tuổi.";

print(text.format(my_wife_age, my_age));

teams = ["Barcelona", "Real Madrid", "Juventus", "Manchester United"];

teams[3] = "Arsenal";

math_scores = [9, 8, 7, 6, 5];

teams.extend(math_scores);

teams.insert(2, "Bayern Munich");

print(teams[0:]);