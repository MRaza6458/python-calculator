height=float(input('enter your height in inches:'))
weight=float(input('enter your weight in pounds:'))

BMI = weight / (height ** 2) * 703
print('BMI =', round(BMI, 1))