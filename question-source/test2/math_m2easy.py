from common import *

QUESTIONS = [
mc(LIN1, "easy", None, "If 7 + 2x = 19, what is the value of x?",
   ["6", "12", "13", "24"],
   "Subtract 7 from both sides: 2x = 12. Divide by 2: x = 6."),

mc(PCT, "easy", None, "A school has 600 students. If 45% of the students walk to school, how many students walk to school?",
   ["270", "45", "135", "330"],
   "45% of 600 is 0.45 × 600 = 270. (330 is the number who do not walk.)"),

spr(RATIO, "easy", "A printer prints 12 pages per minute. At this rate, how many minutes will it take to print 180 pages?",
    ["15"],
    "Divide the pages by the rate: 180 ÷ 12 = 15 minutes."),

mc(LAT, "easy", None, "In an isosceles triangle, the two base angles each measure 40°. What is the measure of the third angle?",
   ["100°", "40°", "50°", "80°"],
   "The angles of a triangle add to 180°. The two base angles total 80°, so the third angle is 180° − 80° = 100°."),

mc(EQX, "easy", None, "Which expression is equivalent to 4(2x − 3) + 5?",
   ["8x − 7", "8x + 2", "6x + 2", "8x − 12"],
   "Distribute: 4(2x − 3) = 8x − 12. Then add 5: 8x − 12 + 5 = 8x − 7."),

mc(LINF, "easy", None, "The function f is defined by f(x) = 10 − 3x. What is the value of f(2)?",
   ["4", "7", "13", "16"],
   "f(2) = 10 − 3(2) = 10 − 6 = 4."),

mc(LIN2, "easy", None, "In the xy-plane, at which point does the graph of y = 5x − 8 cross the y-axis?",
   ["(0, −8)", "(0, 5)", "(−8, 0)", "(5, −8)"],
   "A graph crosses the y-axis where x = 0. Then y = 5(0) − 8 = −8, so the point is (0, −8)."),

spr(DATA1, "easy", "A soccer team scored the following numbers of goals in six games: 2, 0, 3, 1, 3, 3. What is the mean number of goals per game?",
    ["2"],
    "Add the goals: 2 + 0 + 3 + 1 + 3 + 3 = 12. Divide by the 6 games: 12 ÷ 6 = 2."),

spr(NLF, "easy", "The function g is defined by g(x) = 2x². What is the value of g(−3)?",
    ["18"],
    "Square first, then multiply: (−3)² = 9, and 2 × 9 = 18. (A negative number squared is positive.)"),

mc(SYS, "medium", None, "y = x + 4\n2x + y = 19\nWhat is the solution (x, y) to the system of equations above?",
   ["(5, 9)", "(9, 5)", "(3, 7)", "(5, 1)"],
   "Substitute y = x + 4 into the second equation: 2x + x + 4 = 19, so 3x = 15 and x = 5. Then y = 5 + 4 = 9. Check: 2(5) + 9 = 19."),

spr(AREA, "medium", "A triangle has a base of 14 centimeters and an area of 63 square centimeters. What is the height of the triangle, in centimeters?",
    ["9"],
    "Area = (1/2) × base × height, so 63 = (1/2)(14)(h) = 7h. Then h = 63 ÷ 7 = 9."),

mc(INEQ, "medium", None, "Which of the following values of x is a solution to the inequality 2x + 9 < 3?",
   ["−5", "−3", "0", "3"],
   "Subtract 9: 2x < −6. Divide by 2: x < −3. Only −5 is less than −3. (x = −3 makes both sides equal, so it is not a solution.)"),

mc(EQX, "medium", None, "Which expression is equivalent to x² − 25?",
   ["(x − 5)(x + 5)", "(x − 5)²", "(x + 5)²", "(x − 25)(x + 1)"],
   "x² − 25 is a difference of squares: a² − b² = (a − b)(a + b) with a = x and b = 5. Check: (x − 5)(x + 5) = x² + 5x − 5x − 25 = x² − 25."),

mc(PROB, "medium", None, "A spinner is divided into 8 equal sections numbered 1 through 8. If the spinner is spun once, what is the probability that it lands on a number greater than 5?",
   ["3/8", "1/8", "1/2", "5/8"],
   "The numbers greater than 5 are 6, 7, and 8: three of the eight equally likely outcomes. The probability is 3/8."),

mc(LINF, "medium", None, "A tree was 4 feet tall when it was planted and grows 1.5 feet each year. Which function gives the tree's height h, in feet, t years after it was planted?",
   ["h(t) = 4 + 1.5t", "h(t) = 1.5 + 4t", "h(t) = 4(1.5)ᵗ", "h(t) = 5.5t"],
   "The tree starts at 4 feet and adds 1.5 feet per year, a constant rate, so h(t) = 4 + 1.5t. The other choices swap the start and rate, use a growth factor instead of a constant rate, or ignore the starting height."),

spr(NLEQ, "medium", "What is the positive solution to the equation 2x² = 50?",
    ["5"],
    "Divide both sides by 2: x² = 25. So x = 5 or x = −5, and the positive solution is 5."),

mc(TRIG, "medium", None, "The legs of a right triangle have lengths 9 and 12. What is the length of the hypotenuse?",
   ["15", "18", "21", "225"],
   "By the Pythagorean theorem, c² = 9² + 12² = 81 + 144 = 225, so c = 15. (This is a 3-4-5 triangle scaled by 3.)"),

mc(DATA2, "medium", None, "For a group of students, the line of best fit relating hours spent studying, h, to test score, s, is s = 4.5h + 62. Which statement is the best interpretation of 4.5 in this context?",
   ["For each additional hour spent studying, the predicted test score increases by 4.5 points.",
    "A student who does not study is predicted to score 4.5 points.",
    "Each student studied for 4.5 hours.",
    "The highest predicted test score is 4.5 points above 62."],
   "4.5 is the slope: the change in predicted score for each one-unit (one-hour) increase in h. The predicted score with no studying is 62, the y-intercept."),

spr(NLEQ, "medium", "If 2ˣ = 32, what is the value of x?",
    ["5"],
    "Write 32 as a power of 2: 32 = 2 × 2 × 2 × 2 × 2 = 2⁵. So x = 5."),

mc(NLF, "medium", None, "In the xy-plane, the graph of y = (x + 1)(x − 7) is a parabola. What is the x-coordinate of the vertex of the parabola?",
   ["3", "−1", "4", "7"],
   "The parabola crosses the x-axis at x = −1 and x = 7. The vertex lies halfway between them: (−1 + 7) ÷ 2 = 3."),

mc(CIRC, "medium", None, "A circle has a diameter of 10 centimeters. What is the area of the circle, in square centimeters?",
   ["25π", "10π", "20π", "100π"],
   "The radius is half the diameter: 5 cm. Area = πr² = π(5²) = 25π square centimeters. (100π comes from using the diameter as the radius, and 10π is the circumference.)"),

mc(LIN1, "medium", None, "What value of x satisfies the equation 3(x − 2) = x + 10?",
   ["8", "2", "4", "6"],
   "Distribute: 3x − 6 = x + 10. Subtract x and add 6: 2x = 16, so x = 8. Check: 3(6) = 18 and 8 + 10 = 18."),
]
