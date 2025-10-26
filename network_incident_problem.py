#Mauricio Plaza-Cabello
from collections import Counter #count the number of devices in the dictionary
from json_repair import repair_json #fix any discrepancies
import json
import time

def read_data():
	#open file to read
	with open("Network_Services.json", "r") as f:
		content = f.read()
	#fix any discrepencies
	filtered_content = repair_json(content)
	#load filtered json string to data
	data = json.loads(filtered_content)
	return(data)

def team_devices(data):
	#counts each team's devices
	cnt = Counter(d['assignmentgroup'] for d in data)
	#table for each team's devices 
	print(f"{'TEAM':<25}| # of Device's\n{'-'*55}")
	for team, num in sorted(cnt.items()):
		print(f"{team:<25}: {num}")
	print('\n')

def relay_alert(data, timestamp):
	for d in data:
		print(f"{timestamp}\nEmail: {d['email']}")
		print(f"To: { d['assignmentgroup']} ")
		print(f"Subject: ALERT {d['device_type']} down.")
		print(f"Description:\nThe {d['device_type']}: {d['name']} at {d['site']}\nis having trouble.")
		print('-' * 55)

def overnight_alert(data, timestamp):
	for d in data:
		print(f"{timestamp}\nEmail: {d['email']}")
		print(f"To: {d['assignmentgroup']} OFFSHORE SUPPORT TEAM ")
		print(f"Subject: ALERT {d['device_type']} down.")
		print(f"Description:\nThe {d['device_type']}: {d['name']} at {d['site']}\nis having trouble.")
		print('-' * 55)

def main():
	#timestamp
	timestamp = time.strftime("%Y-%m-%d %H:%M:%S", time.localtime())
	#current time
	current_time = time.localtime()
	#current hour
	hour = current_time.tm_hour 

	#validates and reads data
	data = read_data()

	#lists teams and num of devices
	team_devices(data)

	#day and nite alert notifications
	if 8 <= hour < 18: 
		relay_alert(data, timestamp)
	else:
		overnight_alert(data, timestamp)

if __name__ == "__main__":
	main()