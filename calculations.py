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

def calculateWealth(monthlyInvestment, duration):
    idleCash = []
    fd = []
    nifty = []

    for y in range(1, duration + 1):
        cash = monthlyInvestment * 12 * y
        realCash = cash / pow(1.06, y)

        fd_wealth = calculateFutureSIP(monthlyInvestment, 6.5, y)
        nifty_wealth = calculateFutureSIP(monthlyInvestment, 12, y)

        idleCash.append(realCash)
        fd.append(fd_wealth)
        nifty.append(nifty_wealth)

    return {
        "IdleCash" : idleCash,
        "FD" : fd,
        "Nifty" : nifty
    }

def milestoneCalculator(nifty):
    targets = [1000000, 2500000, 5000000, 7500000, 10000000]
    milestones = {}

    for t in targets:
        year = None

        for y, w in enumerate(nifty, start=1):
            if w >= t:
                year = y
                break

        milestones[t] = year
    return milestones

def calculateAsset(currentPrice, duration):
    inflationRate = 0.06

    futurePrice = currentPrice * pow(1 + inflationRate, duration)

    months = duration * 12
    days = duration * 365

    monthlySavings = futurePrice / months
    dailySavings = futurePrice / days

    return{
        "Future Price" : futurePrice,
        "Monthly Savings" : monthlySavings,
        "Daily Savings" : dailySavings
    }

def calculateBuyOrInvest(lumpSum, monthlyInvestment, annualRate, duration):
    monthlyRate = (annualRate / 12) * 0.01
    months = duration * 12

    lumpSumfutureValue = lumpSum * pow(1 + monthlyRate, months)

    sipFutureValue = calculateFutureSIP(
        monthlyInvestment, 
        annualRate, 
        duration
    )

    invest = lumpSumfutureValue + sipFutureValue
    buy = sipFutureValue

    opportunityCost = invest - buy

    return{
        "Lump Sum Future Value" : lumpSumfutureValue,
        "Invest" : invest,
        "Buy" : buy,
        "Opporunity Cost" : opportunityCost
    }

