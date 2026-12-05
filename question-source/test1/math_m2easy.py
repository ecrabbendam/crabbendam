from common import *

QUESTIONS = [
mc(LIN1, "easy", None, "If 5x − 8 = 17, what is the value of x?",
   ["5", "9", "15", "25"],
   "Add 8 to both sides: 5x = 25. Divide by 5: x = 5."),

mc(PCT, "easy", None, "A shirt originally costs $40. It is on sale for 25% off. What is the sale price of the shirt?",
   ["$30", "$10", "$15", "$25"],
   "25% of $40 is $10, so the sale price is $40 − $10 = $30. ($10 is the discount, not the price.)"),

spr(RATIO, "easy", "A bread recipe uses 3 cups of flour to make 2 loaves. At this rate, how many cups of flour are needed to make 8 loaves?",
    ["12"],
    "8 loaves is 4 times as many as 2 loaves, so the recipe needs 4 × 3 = 12 cups of flour."),

mc(LAT, "easy", None, "Two angles of a triangle measure 50° and 60°. What is the measure of the third angle?",
   ["70°", "10°", "50°", "60°"],
   "The angles of a triangle add to 180°, so the third angle is 180° − 50° − 60° = 70°."),

mc(EQX, "easy", None, "Which expression is equivalent to 3(x + 4) − 2x?",
   ["x + 12", "x + 4", "5x + 12", "x + 7"],
   "Distribute: 3x + 12 − 2x. Combine like terms: x + 12."),

spr(LINF, "easy", "The function g is defined by g(x) = 2x + 3. What is the value of g(−4)?",
    ["-5", "−5"],
    "g(−4) = 2(−4) + 3 = −8 + 3 = −5."),

mc(LIN2, "easy", None, "What is the slope of the line with equation 2y = 6x − 4?",
   ["3", "−2", "2", "6"],
   "Divide both sides by 2 to get y = 3x − 2. In the form y = mx + b, the slope m is 3."),

mc(DATA1, "easy", None, "The test scores of five students are 70, 80, 85, 85, and 90. What is the mode of the scores?",
   ["85", "80", "82", "90"],
   "The mode is the value that appears most often. 85 appears twice, more than any other score. (82 is the mean.)"),

mc(NLF, "easy", None, "The function f is defined by f(x) = x² + 1. What is the value of f(3)?",
   ["10", "7", "9", "16"],
   "f(3) = 3² + 1 = 9 + 1 = 10."),

mc(SYS, "medium", None, "y = 2x\nx + y = 9\nWhat is the solution (x, y) to the system of equations above?",
   ["(3, 6)", "(6, 3)", "(2, 7)", "(4.5, 4.5)"],
   "Substitute y = 2x into the second equation: x + 2x = 9, so 3x = 9 and x = 3. Then y = 2(3) = 6."),

spr(AREA, "medium", "A cube has edges of length 4 inches. What is the volume of the cube, in cubic inches?",
    ["64"],
    "The volume of a cube is edge³ = 4 × 4 × 4 = 64 cubic inches."),

mc(INEQ, "medium", None, "Which of the following values of x satisfies the inequality 3x − 5 > 10?",
   ["6", "2", "4", "5"],
   "Add 5: 3x > 15. Divide by 3: x > 5. Only 6 is greater than 5. (x = 5 makes 3x − 5 equal to 10, not greater.)"),

mc(EQX, "medium", None, "Which expression is equivalent to x² + 7x + 12?",
   ["(x + 3)(x + 4)", "(x + 2)(x + 6)", "(x − 3)(x − 4)", "(x + 1)(x + 12)"],
   "Find two numbers that multiply to 12 and add to 7: 3 and 4. So x² + 7x + 12 = (x + 3)(x + 4). (2 and 6 multiply to 12 but add to 8.)"),

mc(PROB, "medium", None, "A bag contains 5 red marbles, 3 blue marbles, and 2 green marbles. If one marble is chosen at random, what is the probability that it is blue?",
   ["3/10", "1/5", "1/3", "1/2"],
   "There are 5 + 3 + 2 = 10 marbles, and 3 are blue, so the probability is 3/10."),

mc(LINF, "medium", None, "A plumber charges a fixed fee plus an hourly rate. The total charge C, in dollars, for a job that takes h hours is given by C = 45h + 60. What is the best interpretation of 45 in this context?",
   ["The charge for each hour of work", "The fixed fee charged for every job", "The total charge for a 1-hour job", "The number of hours the job takes"],
   "45 is multiplied by the number of hours, so it is the amount added for each hour: the hourly rate. The fixed fee is 60, and a 1-hour job costs 45 + 60 = 105."),

spr(NLEQ, "medium", "What is the sum of the solutions to the equation (x − 3)² = 16?",
    ["6"],
    "Take square roots: x − 3 = 4 or x − 3 = −4, so x = 7 or x = −1. The sum is 7 + (−1) = 6."),

mc(TRIG, "medium", None, "A right triangle has a hypotenuse of length 10 and one leg of length 6. What is the length of the other leg?",
   ["8", "12", "14", "16"],
   "By the Pythagorean theorem, 6² + b² = 10², so 36 + b² = 100, b² = 64, and b = 8."),

mc(DATA2, "medium", None, "A student measured the height of a plant every week. The line of best fit for the data is y = 2.5x + 10, where y is the plant's height in centimeters and x is the number of weeks since the first measurement. According to the line of best fit, what is the predicted height of the plant, in centimeters, 6 weeks after the first measurement?",
   ["25", "15", "22.5", "60"],
   "Substitute x = 6: y = 2.5(6) + 10 = 15 + 10 = 25 centimeters."),

spr(LIN1, "medium", "What value of x satisfies the equation 2(x + 5) = 3x − 4?",
    ["14"],
    "Distribute: 2x + 10 = 3x − 4. Subtract 2x from both sides: 10 = x − 4. Add 4: x = 14."),

mc(NLF, "medium", None, "The function P(t) = 300(1.05)ᵗ models the population of a town, in thousands, t years after 2020. Which statement best describes the meaning of 1.05 in this model?",
   ["The population increases by 5% each year.",
    "The population increases by 105% each year.",
    "The population increases by 1,050 people each year.",
    "The population in 2020 was 1.05 thousand."],
   "Multiplying by 1.05 each year means the population is 105% of the previous year's, which is an increase of 5% per year. The 2020 population is 300 thousand (the value when t = 0)."),

mc(CIRC, "medium", None, "A circle has a radius of 5 centimeters. What is the circumference of the circle, in centimeters?",
   ["10π", "5π", "25π", "50π"],
   "Circumference = 2πr = 2π(5) = 10π centimeters. (25π is the area.)"),

spr(NLEQ, "medium", "If x > 0 and x² − 2x = 8, what is the value of x?",
    ["4"],
    "Rewrite as x² − 2x − 8 = 0 and factor: (x − 4)(x + 2) = 0. So x = 4 or x = −2. Since x > 0, x = 4."),
]
