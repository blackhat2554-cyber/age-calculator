
from datetime import datetime, date
from dateutil.relativedelta import relativedelta
from bornomala._calendar import gregorian_to_bangla
import calendar

# English weekday names
english_weekdays = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday", "Saturday", "Sunday"
]

# Bangla weekday names
bangla_weekdays = [
    "সোমবার", "মঙ্গলবার", "বুধবার",
    "বৃহস্পতিবার", "শুক্রবার", "শনিবার", "রবিবার"
]

# ==============================
# 1. Birth date and time input
# ==============================

birth_year = int(input("Birth year: "))
birth_month = int(input("Birth month: "))
birth_day = int(input("Birth day: "))

birth_hour = int(input("Birth hour (0-23): "))
birth_minute = int(input("Birth minute (0-59): "))
birth_second = int(input("Birth second (0-59): "))

birth_date = datetime(
    birth_year,
    birth_month,
    birth_day,
    birth_hour,
    birth_minute,
    birth_second
)

# ==============================
# 2. Current date and time
# ==============================

now = datetime.now().replace(microsecond=0)

if birth_date > now:
    print("Error: Birth date cannot be in the future.")
    raise SystemExit

# ==============================
# 3. Calculate exact age
# ==============================

age = relativedelta(now, birth_date)

years = age.years
months = age.months
days = age.days
hours = age.hours
minutes = age.minutes
seconds = age.seconds

# ==============================
# 4. Total time lived
# ==============================

total_seconds = int((now - birth_date).total_seconds())

total_days = total_seconds // 86400
total_hours = total_seconds // 3600
total_minutes = total_seconds // 60

# ==============================
# 5. Find next birthday
# ==============================

def make_birthday(year):
    # Handle February 29 in non-leap years
    last_day = calendar.monthrange(
        year, birth_month
    )[1]

    day = min(birth_day, last_day)

    return datetime(
        year,
        birth_month,
        day,
        birth_hour,
        birth_minute,
        birth_second
    )

next_birthday = make_birthday(now.year)

if next_birthday <= now:
    next_birthday = make_birthday(now.year + 1)

# ==============================
# 6. Birthday countdown
# ==============================

remaining = relativedelta(next_birthday, now)

remaining_years = remaining.years
remaining_months = remaining.months
remaining_days = remaining.days
remaining_hours = remaining.hours
remaining_minutes = remaining.minutes
remaining_seconds = remaining.seconds

total_remaining_seconds = int(
    (next_birthday - now).total_seconds()
)

countdown_days = total_remaining_seconds // 86400

countdown_hours = (
    total_remaining_seconds % 86400
) // 3600

countdown_minutes = (
    total_remaining_seconds % 3600
) // 60

countdown_seconds = total_remaining_seconds % 60

# ==============================
# 7. Bangla calendar conversion
# ==============================

birth_bangla = gregorian_to_bangla(
    birth_date.date()
)

today_bangla = gregorian_to_bangla(
    now.date()
)

next_birthday_bangla = gregorian_to_bangla(
    next_birthday.date()
)

# ==============================
# 8. Weekday calculation
# ==============================

birth_weekday = english_weekdays[
    birth_date.weekday()
]

birth_weekday_bn = bangla_weekdays[
    birth_date.weekday()
]

today_weekday = english_weekdays[
    now.weekday()
]

today_weekday_bn = bangla_weekdays[
    now.weekday()
]

next_weekday = english_weekdays[
    next_birthday.weekday()
]

next_weekday_bn = bangla_weekdays[
    next_birthday.weekday()
]

# ==============================
# 9. Display results
# ==============================

print("\n========== AGE CALCULATOR ==========")

print("\nBirth date and time:")
print(birth_date)

print("Birth date (Bangla):")
print(birth_bangla)

print("Birth weekday:", birth_weekday)
print("জন্মবার:", birth_weekday_bn)

print("\nCurrent date and time:")
print(now)

print("Today's Bangla date:")
print(today_bangla)

print("Today's weekday:", today_weekday)
print("আজকের বার:", today_weekday_bn)

print("\nYour age:")
print(
    years, "years",
    months, "months",
    days, "days",
    hours, "hours",
    minutes, "minutes",
    seconds, "seconds"
)

print("\nTotal time lived:")
print("Total days:", total_days)
print("Total hours:", total_hours)
print("Total minutes:", total_minutes)
print("Total seconds:", total_seconds)

print("\n========== NEXT BIRTHDAY ==========")

print("English date:", next_birthday)
print("Bangla date:", next_birthday_bangla)

print("Weekday:", next_weekday)
print("বাংলা বার:", next_weekday_bn)

print("\nTime remaining:")
print(
    remaining_years, "years",
    remaining_months, "months",
    remaining_days, "days",
    remaining_hours, "hours",
    remaining_minutes, "minutes",
    remaining_seconds, "seconds"
)

print("\nCountdown:")
print(
    countdown_days, "days",
    countdown_hours, "hours",
    countdown_minutes, "minutes",
    countdown_seconds, "seconds"
)

if years >= 18:
    print("\nYou are an adult")
else:
    print("\nYou are under 18")

