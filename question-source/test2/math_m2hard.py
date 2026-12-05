from common import *

QUESTIONS = [
spr(LIN1, "medium", "What value of x satisfies the equation x/4 − 3 = x/6 + 1?",
    ["48"],
    "Multiply every term by 12 to clear the fractions: 3x − 36 = 2x + 12. Subtract 2x and add 36: x = 48. Check: 48/4 − 3 = 9 and 48/6 + 1 = 9."),

mc(PCT, "medium", None, "A store raises the wholesale price of a lamp by 40% to set its regular price. During a sale, the lamp is sold for 25% off the regular price, for a sale price of $84. What was the wholesale price of the lamp?",
   ["$80", "$60", "$70", "$84"],
   "The sale price is the wholesale price W times 1.40 times 0.75: 1.05W = 84, so W = 84 ÷ 1.05 = $80. Check: $80 × 1.40 = $112, and 75% of $112 is $84."),

mc(LIN2, "medium", None, "In the xy-plane, line ℓ is parallel to the line 3x − 4y = 12 and passes through the point (8, 1). What is the y-coordinate of the y-intercept of line ℓ?",
   ["−5", "−3", "3", "5"],
   "Rewrite 3x − 4y = 12 as y = (3/4)x − 3, so the slope is 3/4. Parallel lines have equal slopes: y − 1 = (3/4)(x − 8), so y = (3/4)x − 6 + 1 = (3/4)x − 5. The y-intercept is (0, −5)."),

mc(EQX, "medium", None, "Which expression is equivalent to (x + 3)/(x − 1) − 4/(x − 1), for x ≠ 1?",
   ["1", "x − 1", "(x + 7)/(x − 1)", "(x − 1)/(x + 3)"],
   "The fractions have the same denominator, so subtract the numerators: (x + 3 − 4)/(x − 1) = (x − 1)/(x − 1). Since x ≠ 1, this equals 1."),

mc(AREA, "medium", None, "A sphere has a volume of 36π cubic inches. What is the radius of the sphere, in inches?",
   ["3", "1.5", "9", "27"],
   "V = (4/3)πr³, so (4/3)πr³ = 36π. Divide by π and multiply by 3/4: r³ = 27, so r = 3."),

spr(SYS, "medium", "A theater sold 200 tickets for a show. Adult tickets cost $12 each, and student tickets cost $8 each. If the total amount collected was $2,040, how many adult tickets were sold?",
    ["110"],
    "Let a be adult tickets and s student tickets: a + s = 200 and 12a + 8s = 2,040. Substitute s = 200 − a: 12a + 1,600 − 8a = 2,040, so 4a = 440 and a = 110. (Check: 110 × 12 + 90 × 8 = 1,320 + 720 = 2,040.)"),

mc(RATIO, "medium", None, "A runner completes a 10-kilometer race in 50 minutes. Using 1 mile = 1.6 kilometers, what was the runner's average speed, in miles per hour?",
   ["7.5", "5.2", "9.6", "12"],
   "10 km ÷ 1.6 = 6.25 miles. 50 minutes is 50/60 = 5/6 of an hour. Speed = 6.25 ÷ (5/6) = 6.25 × 6/5 = 7.5 miles per hour. (12 is the speed in kilometers per hour.)"),

mc(NLF, "hard", None, "The function f is defined by f(x) = 2(x − 3)² − 8. Which statement about the graph of y = f(x) in the xy-plane is true?",
   ["Its vertex is (3, −8), and it crosses the x-axis at x = 1 and x = 5.",
    "Its vertex is (−3, −8), and it crosses the x-axis at x = −5 and x = −1.",
    "Its vertex is (3, −8), and it does not cross the x-axis.",
    "Its vertex is (3, 8), and it crosses the x-axis at x = 1 and x = 5."],
   "In vertex form a(x − h)² + k, the vertex is (h, k) = (3, −8). Since a = 2 is positive and the vertex is below the x-axis, the graph crosses it. Solve 2(x − 3)² = 8: (x − 3)² = 4, so x − 3 = ±2, giving x = 1 and x = 5."),

mc(INEQ, "hard", None, "A delivery van can carry at most 2,000 pounds of cargo. It is loaded with x boxes weighing 40 pounds each and y boxes weighing 25 pounds each. If the van must carry at least 10 of the 40-pound boxes, what is the greatest possible number of 25-pound boxes it can carry?",
   ["64", "48", "70", "80"],
   "The weight limit is 40x + 25y ≤ 2,000 with x ≥ 10. To leave the most room for 25-pound boxes, use the fewest 40-pound boxes, x = 10: 400 + 25y ≤ 2,000, so 25y ≤ 1,600 and y ≤ 64."),

mc(DATA1, "hard", None, "Data set A: 10, 20, 30, 40, 50\nData set B: 28, 29, 30, 31, 32\nWhich statement about data sets A and B is true?",
   ["The means are equal, and the standard deviation of data set A is greater.",
    "The means are equal, and the standard deviation of data set B is greater.",
    "The mean of data set A is greater, and the standard deviations are equal.",
    "The means are equal, and the standard deviations are equal."],
   "Both sets are symmetric around 30, so both means are 30. Standard deviation measures spread: A's values are spread far from 30, while B's are all within 2 of 30, so A has the greater standard deviation."),

spr(LINF, "hard", "The function f is linear. If f(−1) = 9 and the graph of y = f(x) crosses the x-axis at x = 2, what is the value of f(5)?",
    ["-9", "−9"],
    "The graph passes through (−1, 9) and (2, 0). Slope = (0 − 9) ÷ (2 − (−1)) = −9 ÷ 3 = −3. From x = 2 to x = 5, x increases by 3, so f changes by −3 × 3 = −9: f(5) = 0 − 9 = −9."),

mc(NLEQ, "hard", None, "x² + y² = 25\ny = x + 1\nWhich ordered pair (x, y) is a solution to the system of equations above?",
   ["(3, 4)", "(4, 3)", "(−3, −4)", "(4, 5)"],
   "Substitute y = x + 1: x² + (x + 1)² = 25, so 2x² + 2x + 1 = 25, 2x² + 2x − 24 = 0, and x² + x − 12 = 0. Factor: (x + 4)(x − 3) = 0, so x = 3 or x = −4. The solutions are (3, 4) and (−4, −3). Only (3, 4) is listed. (Each of the other choices fails y = x + 1.)"),

spr(TRIG, "hard", "In right triangle ABC, angle C is the right angle and sin A = 0.6. What is the value of tan B?",
    ["4/3", "1.333", "1.334"],
    "sin A = 0.6 = 3/5, so the side opposite A is 3 and the hypotenuse is 5; the remaining side is 4 (a 3-4-5 triangle). The side opposite A is adjacent to B, and the side adjacent to A is opposite B. So tan B = opposite ÷ adjacent = 4/3."),

mc(MOE, "hard", None, "A polling firm surveyed a random sample of 400 likely voters in a city and estimated that 52% of likely voters support a proposed park, with a margin of error of 4 percentage points. Which statement is most appropriate based on this information?",
   ["It is plausible that between 48% and 56% of all likely voters in the city support the park.",
    "Exactly 52% of all likely voters in the city support the park.",
    "The park proposal is certain to pass, because 52% is greater than 50%.",
    "Surveying a larger random sample would likely produce a larger margin of error."],
   "The margin of error gives a range of plausible values: 52% ± 4% is 48% to 56%. A sample estimate is not exact, the range includes values below 50%, so passage is not certain, and larger samples usually give smaller margins of error, not larger ones."),

mc(EQX, "hard", None, "If (x² − kx + 12)/(x − 3) = x − 4 for all x ≠ 3, where k is a constant, what is the value of k?",
   ["7", "1", "4", "12"],
   "Multiply both sides by (x − 3): x² − kx + 12 = (x − 3)(x − 4) = x² − 7x + 12. Matching the x terms gives k = 7."),

mc(STUDY, "hard", None, "A researcher selected 300 students at random from a large high school. She randomly assigned half of them to use a new vocabulary app for one month; the other half did not use the app. At the end of the month, the students who used the app showed significantly greater improvement on a vocabulary test. Which conclusion is best supported by the study?",
   ["Using the app likely causes greater vocabulary improvement for students at this high school.",
    "Using the app likely causes greater vocabulary improvement for all high school students in the country.",
    "No conclusion about cause and effect can be drawn, because the students were not chosen from several schools.",
    "Every student at the school who uses the app will improve more than every student who does not."],
   "Random assignment to groups supports a cause-and-effect conclusion, and random selection from this school lets the result be generalized to this school's students, but not to students everywhere. The study shows an average effect, not a guarantee for every individual."),

mc(CIRC, "hard", None, "In the xy-plane, a circle has center (2, 3), and the point (5, 7) lies on the circle. What is the slope of the line tangent to the circle at (5, 7)?",
   ["−3/4", "−4/3", "3/4", "4/3"],
   "A tangent line is perpendicular to the radius at the point of tangency. The radius from (2, 3) to (5, 7) has slope (7 − 3) ÷ (5 − 2) = 4/3. The perpendicular slope is the negative reciprocal: −3/4."),

spr(NLF, "hard", "An app had 1,500 users when it launched, and the number of users triples every 4 months. How many months after launch will the app have 13,500 users?",
    ["8"],
    "13,500 ÷ 1,500 = 9 = 3², so the number of users must triple twice. Each tripling takes 4 months, so it takes 2 × 4 = 8 months."),

mc(LAT, "hard", None, "In triangle ABC, AB = AC, and the measure of angle A is 3 times the measure of angle B. What is the measure of angle A?",
   ["108°", "36°", "72°", "90°"],
   "AB = AC means the angles opposite those sides, angles C and B, are equal. Let angle B = angle C = b. Then angle A = 3b, and 3b + b + b = 180°, so b = 36° and angle A = 108°."),

spr(NLEQ, "hard", "What value of x satisfies the equation √(2x + 7) = x + 2?",
    ["1"],
    "Square both sides: 2x + 7 = x² + 4x + 4, so x² + 2x − 3 = 0 and (x + 3)(x − 1) = 0. Check both: x = 1 gives √9 = 3 and 1 + 2 = 3 (works). x = −3 gives √1 = 1 but −3 + 2 = −1 (fails, because a square root cannot be negative). So x = 1."),

mc(SYS, "hard", None, "3x + ay = 12\nbx + 4y = 16\nIn the system of equations above, a and b are constants. If the system has infinitely many solutions, what is the value of a + b?",
   ["7", "1", "4", "6"],
   "Infinitely many solutions means the second equation is a multiple of the first. The constants give the multiple: 16 ÷ 12 = 4/3. So b = 3 × 4/3 = 4 and 4 = a × 4/3, giving a = 3. Then a + b = 7."),

mc(NLF, "hard", None, "The function f is defined by f(x) = a(x − 2)(x − 8), where a is a negative constant. Which statement must be true?",
   ["f has a maximum value at x = 5.",
    "f has a minimum value at x = 5.",
    "f has a maximum value at x = 2.",
    "f(0) is greater than 0."],
   "The zeros are x = 2 and x = 8, so the vertex is halfway between, at x = 5. Because a is negative, the parabola opens downward, so the vertex is a maximum. Also f(0) = a(−2)(−8) = 16a, which is negative."),
]
