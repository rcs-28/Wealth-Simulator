def calculateFutureSIP(monthlyInvestment, annualRate, duration):
    r = (annualRate / 12) * 0.01
    if r == 0:
        return monthlyInvestment * (duration * 12)
    
    val = pow(1 + r, duration * 12)
    form = (val - 1) / r 
    wealth = monthlyInvestment * form
    
    return wealth

def generateYearly(monthlyInvestment, annualRate, duration):
    yearlyWealth = []

    for y in range(1, duration + 1):
        wealth = calculateFutureSIP(monthlyInvestment, annualRate, y)
        yearlyWealth.append(wealth)

    return yearlyWealth

