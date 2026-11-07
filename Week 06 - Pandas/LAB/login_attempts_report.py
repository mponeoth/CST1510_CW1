
# Week 06 - Login Attempts Report
# Findings: Check the results to identify the most suspicious IP.
# Compare total failed attempts and failures in a single session.

import pandas as pd
import matplotlib.pyplot as plt

# 1. LOAD AND LOOK
df = pd.read_csv("Week 06 - Pandas/login_attempts.csv")

print("First five rows:")
print(df.head())

print("\nData types:")
print(df.dtypes)

print("\nTotal sessions:", len(df))

# 2. FILTER - THREE OR MORE FAILURES
failed_sessions = df[df["failed"] >= 3]

print("\nSessions with 3 or more failed attempts:")
print(failed_sessions)

# 3. GROUP - TOTAL FAILURES PER IP
failed_by_ip = df.groupby("ip")["failed"].sum()

print("\nTotal failed attempts per IP:")
print(failed_by_ip)

# 4. SORT - MOST FAILED ATTEMPTS
sorted_ips = failed_by_ip.sort_values(ascending=False)

print("\nIPs ranked by total failures:")
print(sorted_ips)

print("\nIP with the most failures:", sorted_ips.index[0])

# 5. FLAG SUSPICIOUS SESSIONS
df["suspicious"] = df["failed"].apply(
    lambda x: True if x >= 3 else False
)

print("\nSuspicious sessions:")
print(df)

# 6. CREATE AND SAVE A BAR CHART
failed_by_ip.plot(kind="bar")

plt.title("Failed Login Attempts by IP")
plt.xlabel("IP Address")
plt.ylabel("Total Failed Attempts")
plt.tight_layout()

plt.savefig("failed_logins_by_ip.png")
plt.show()

# 7. SAVE SUSPICIOUS ROWS
flagged_ips = df[df["suspicious"] == True]

flagged_ips.to_csv("flagged_ips.csv", index=False)

print("\nFlagged sessions:")
print(flagged_ips)

# 8. FINDINGS
print(
    f"The IP with the highest total failed attempts is {sorted_ips.index[0]}."
)
print(
    "Sessions with 3 or more failures have been flagged for review."
)
