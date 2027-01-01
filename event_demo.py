import json

with open("event_example.json", "r", encoding="utf-8") as file:
    event = json.load(file)

print("Event ID:", event["event_id"])
print("Event Type:", event["event_type"])
print("Source:", event["source"])
print("Armed:", event["armed"])

difference = event["weight_ref_g"] - event["weight_now_g"]

print("Weight difference:", difference, "g")
