from collections import Counter
from statistics import median
import math
import pandas as pd
def main():
 alldata = []
 while True:
  while True:
    datainput = input("Type the numbers one by one: ").strip()
    input_check = datainput.split()
    
    if len(input_check) != 1:
        print("Please type exactly one number.")
        continue
    try:
        datainput = float(input_check[0])
        break
    except ValueError:
        print("Please enter a valid number.")
  alldata.append(datainput)
  print("This is the current data set.", alldata)
  while True:
   checkinput = input("is that all? (Y/N): ").capitalize()
   if checkinput == "Y":
    everything(alldata)
    return
   elif checkinput == "N":
    print("Repeating...")
    break
   else:
    print("Enter only Y or N.")

def everything(data):
  print("This is the mean:", mean(data))
  print("This is the mode", mode(data))
  print("This is the median", medianfunc(data))
  print("This is the variance", variance(data))
  print("This is the standard deviation", s_dev(data))
  testskew = skew(data)
  if testskew > 0:
    print("This is the skewness", testskew, "Positively skewed")
  elif testskew < 0:
    print("This is the skewness", testskew, "Negatively skewed")
  elif testskew == 0:
    print("This is the skewness", testskew, "Symmetric distribution")
  testkurt = kurtosis(data)
  if testkurt == 3:
    print("This is the measure", testkurt, "Mesokurtic")
  elif testkurt > 3:
    print("This is the measure", testkurt, "Leptokurtic")
  elif testkurt < 3:
    print("This is the measure", testkurt, "Platykurtic")
  while True:
   checkinput = input("Do you want the tables? (Y/N): ").capitalize()
   if checkinput == "Y":
    tables(data)
    return
   elif checkinput == "N":
    print("end")
    break
   else:
    print("Enter only Y or N.")

def tables(data):
  meanresults = []
  meanresults2 = []
  meanresults4 = []
  testmean = mean(data)
  for x in data:
    meanresults.append((x-testmean))
  for x in data:
    meanresults2.append((x-testmean) ** 2)
  for x in data:
    meanresults4.append((x-testmean) ** 4)
  results = {
    "x": data,
    "x-x̄": meanresults,
    "(x-x̄)²": meanresults2,
    "(x-x̄)⁴": meanresults4
  }
  df = pd.DataFrame(results)
  print(df) 
  
def mean(data):
 meanadd = sum(data)
 return (meanadd / len(data))

def mode(data):
 counter = Counter(data)
 max_count = max(counter.values())
 modes = [num for num, count in counter.items() if count == max_count]

 if len(modes) == 1:
  return modes[0]
 else:
  return mean(modes)
  
def medianfunc(data):
  return median(data)

def variance(data):
  vardiff = []
  testmean = mean(data)
  for x in data:
    vardiff.append((x-testmean) ** 2)
  varsum = sum(vardiff)
  varresult = varsum / (len(vardiff)- 1)
  return varresult

def s_dev(data):
  var = variance(data)
  s_deviation = math.sqrt(var)
  return s_deviation

def skew(data):
  testdev = s_dev(data)
  testmean = mean(data)
  testmode = mode(data)
  skewresult = (testmean - testmode) / testdev
  return skewresult

def skew3(data):
  testmean = mean(data)
  testmedian = median(data)
  testdev = s_dev(data)
  return (3 * (testmean - testmedian)) / testdev

def kurtosis(data):
  kurtdiff = []
  testmean = mean(data)
  testdev = s_dev(data)
  for x in data:
    kurtdiff.append((x-testmean) ** 4)
  kurtsum = sum(kurtdiff)
  kurtresult = kurtsum / (len(kurtdiff) * (testdev ** 4))  
  return kurtresult

if __name__ == "__main__":
  #main()
  pass

everything([102, 103, 103, 104, 104, 104, 104, 105, 105, 105, 105, 106, 106, 107])
