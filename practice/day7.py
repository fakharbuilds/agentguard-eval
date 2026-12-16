margin_per_seat_usd = 1800
usd_to_pkr = 276
margin_pkr = margin_per_seat_usd * usd_to_pkr

print("Ek seat margin PKR:", margin_pkr)
print("2 lakh ke liye seats:", 200000 / margin_pkr)
print("4 crore ke liye seats:", 40000000 / margin_pkr)
