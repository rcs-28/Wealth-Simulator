def calculateFutureSIP(monthlyInvestment, annualRate, duration):
    r = (annualRate / 12) * 0.01
    val = pow(1 + r, duration * 12)
    form = (val - 1) / r 
    wealth = monthlyInvestment * form
    return wealth   