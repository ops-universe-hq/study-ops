import datetime

class Solution:
    def dayOfTheWeek(self, day: int, month: int, year: int) -> str:
        days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        # datetime.date.weekday() returns 0 for Monday through 6 for Sunday
        # The problem expects "Sunday" to correspond to some specific order, but let's check:
        # datetime: 0=Mon, 1=Tue, 2=Wed, 3=Thu, 4=Fri, 5=Sat, 6=Sun
        # Let's map it correctly using Python's standard library.
        target_date = datetime.date(year, month, day)
        # weekday() -> 0:Mon, 1:Tue, 2:Wed, 3:Thu, 4:Fri, 5:Sat, 6:Sun
        # Let's list them in order starting from Monday:
        # ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
        return days[target_date.weekday()]
