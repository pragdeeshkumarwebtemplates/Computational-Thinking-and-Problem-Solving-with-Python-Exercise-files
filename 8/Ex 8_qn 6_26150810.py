import numpy as np

traffic = np.array([
[120, 150, 180, 220],
[250, 280, 300, 350],
[90, 110, 130, 150],
[320, 350, 380, 420],
[180, 200, 220, 250]
])

junctions = np.array([
"T Nagar",
"Guindy",
"Adyar",
"Anna Salai",
"Velachery"
])

time_slots = np.array([
"8-9 AM",
"9-10 AM",
"10-11 AM",
"11-12 PM"
])


print(np.ndim(traffic), np.shape(traffic), np.size(traffic), traffic.dtype)
print(np.sum(traffic[:, time_slots == "10-11 AM"]))
print(traffic[junctions == "Guindy"])
print(traffic[:, :2])
print(np.sum(traffic, axis=1))
print(np.mean(traffic, axis=1))
print(np.sum(traffic, axis=0))
print(traffic + 50)
print(traffic[traffic > 300])
print(np.where(np.sum(traffic, axis=1) > 1000))
print(np.where([traffic == np.max(np.sum(traffic)), traffic == np.min(np.sum(traffic))]))
sum_j = np.sum(traffic, axis=1)
sort_ju = junctions[np.argsort(sum_j)]
print(sort_ju)
print(np.argsort(sort_ju)[::-1])
print(np.unique(traffic))
print(np.argmax(np.sum(traffic, axis=0)))
avgg = np.mean(traffic, axis=1)
print(junctions[avgg>250])
print(np.where([traffic == np.max(traffic)]))
print(np.vstack([traffic, [140,160,190,210]]))
