
# Week 06 - Server Fleet Report
# Findings: srv-03 has the highest usage at 120%.
# The analysis compares server usage across three regions.

import pandas as pd
import matplotlib.pyplot as plt

# 1. LOAD AND LOOK
servers = pd.read_csv(
    "01 - Series and DataFrame/examples/servers.csv"
)

print("First five rows:")
print(servers.head())

print("\nData types:")
print(servers.dtypes)

print("\nNumber of servers:", len(servers))
print("Number of columns:", len(servers.columns))

# 2. ADD A PERCENT COLUMN
servers["percent"] = (
    servers["used"] / servers["total"]
) * 100

# 3. FILTER SERVERS AT OR ABOVE 90%
at_risk = servers[servers["percent"] >= 90]

print("\nServers at or above 90%:")
print(at_risk)
print("Number at or above 90%:", len(at_risk))

# 4. AVERAGE USAGE BY REGION
region_average = servers.groupby("region")["percent"].mean()

print("\nAverage usage by region:")
print(region_average)

# 5. FIND THE MOST AT-RISK SERVER
most_at_risk = servers.sort_values(
    "percent", ascending=False
).head(1)

print("\nMost at-risk server:")
print(most_at_risk)

# 6. CLASSIFY SERVERS
servers["status"] = servers["percent"].apply(
    lambda x: "OVER LIMIT" if x >= 100
    else "WARNING" if x >= 90
    else "OK"
)

print("\nServer status:")
print(servers[["hostname", "percent", "status"]])

# 7. CREATE AND SAVE A BAR CHART
servers["status"].value_counts().plot(kind="bar")

plt.title("Number of Servers by Status")
plt.xlabel("Status")
plt.ylabel("Number of Servers")
plt.tight_layout()

plt.savefig("server_status_chart.png")
plt.show()

# 8. SAVE OVER LIMIT SERVERS
over_limit = servers[servers["status"] == "OVER LIMIT"]

over_limit.to_csv("servers_at_risk.csv", index=False)

print("\nOver limit servers:")
print(over_limit)
