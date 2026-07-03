# 1. Create a list and print it
my_fav_apps = ["Instagram", "Spotify", "YouTube", "Chrome", "Zomato"]
print("Original list:", my_fav_apps)

# 2. Add a new app using append()
my_fav_apps.append("ChatGPT")
print("After append():", my_fav_apps)

# 3. Insert WhatsApp at the second position (index 1)
my_fav_apps.insert(1, "WhatsApp")
print("After insert():", my_fav_apps)

# 4. Remove an app using remove() and the last app using pop()
my_fav_apps.remove("Zomato")
print("After remove():", my_fav_apps)

my_fav_apps.pop()
print("After pop():", my_fav_apps)

# 5. Sort alphabetically and then reverse the order
my_fav_apps.sort()
print("Sorted list:", my_fav_apps)

my_fav_apps.reverse()
print("Reversed list:", my_fav_apps)