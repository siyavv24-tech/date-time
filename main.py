from datetime import date , time , datetime
#calling the today
#function of date class
today = date.today()
now = datetime.now()
print("today's date is", today)
print("\ncurrent date and time is", now)
# printing date's components
print("\ndate components",today.year , today.month, today.day)

import random #importing module
import time
def getRandomDate(startDate, endDate):#defining function
 print("printing random date between",startDate ,"and",endDate")
 randomGenerator = random.random()
 dateformat = '%m/%d/%y'
 startTime = time.mktime(time.strptime(startDate , dateFormat))
 endtime = time.mktime(time.strptime(endDate , dataFormat))
 randomTime = startTime + randomGenerator *(endTime-startTime)
 randomDate = time.strftime(dateFormat , time.localtime(randomTime))
 return randomDate
#display result
print("random Date =",getRandomDate("1/1/2016","12/12/2018"))
    
