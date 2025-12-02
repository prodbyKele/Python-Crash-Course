locations = ['lachua', 'alemania', 'alpes suizos', 'noruega', 'japon']

print(locations) #Original list.
print(sorted(locations)) #Sorted list without modifying the original.
print(locations) #Showing the original list without modifications.
print(sorted(locations, reverse = True)) #Sorthed list in reverse alphabetical order without modifying the original.
print(locations) #Showing the original list without modifications.
locations.reverse() #Reversing the order of the original list permanently.
print(locations) #Showing the reversed list.
locations.reverse() #Reversing the order of the original list permanently.
print(locations) #Showing the original list again.
locations.sort() #Storing the list in alphabetical order permanently.
print(locations) #Showing the sorted list.
locations.sort(reverse = True) #Storing the list in reversed alphabetical order permanently.
print(locations) #Showing the sorted list.