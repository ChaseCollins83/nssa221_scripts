#Chase Collins
#1/30/2026

import subprocess
import os
while True:
	userInput = input("1. Display the Default Gateway\n2. Test Local Connectivity\n3. Test Remote Connectivity\n4. Test DNS Resolution\n5. Exit/quit the script\n")
	if userInput == "1":
		os.system('cls' if os.name == 'nt' else 'clear')
		print("192.168.207.254")
	elif userInput == "2":
		response = os.system(f"ping -c 1 192.168.207.254")
		if response == 0:
			print("Local connection was successful!")
		else:
			print("Local connection failed.")
		print("\n")
	elif userInput == "3":
		response = os.system(f"ping -c 1 129.21.3.17")
		if response == 0:
			print("Remote connection was successful!")
		else:
			print("Remote connection failed.")
	elif userInput == "4":
		response = os.system(f"ping -c 1 www.google.com")
		if response == 0:
			print("DNS test was successful!")
		else:
			print("DNS test failed.")
	elif userInput == "5":
		break
	else:
		print("Please enter a number from 1-5")
