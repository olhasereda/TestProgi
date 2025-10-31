import pandas as pd
import json

data = [
    {"vehicleID": "V001", "Make": "Toyota", "Model": "Corolla","PartID": "P001", "RecordID": "D001"},
    {"vehicleID": "V002", "Make": "Honda", "Model": "Civic","PartID": "P002", "RecordID": "D002"},
    {"vehicleID": "V003", "Make": None, "Model": "Focus","PartID": "P003", "RecordID": "D003"},
    {"vehicleID": "V004", "Make": "Ford", "Model": None,"PartID": "P004", "RecordID": "D004"},
    {"vehicleID": "V001", "Make": "Toyota", "Model": "Corolla","PartID": "P005", "RecordID": "D005"},
    {"vehicleID": "V005", "Make": "Mazda", "Model": "3","PartID": "P006", "RecordID": None},
    {"vehicleID": "999", "Make": "Tesla", "Model": "Model S","PartID": "P007", "RecordID": "D007"},
    {"vehicleID": "006", "Make": "Hyundai", "Model": "Elantra","PartID": "P002", "RecordID": "D008"},
]

df = pd.DataFrame(data)

required_fields = ["vehicleID", "Make", "Model", "PartID", "RecordID"]

validation_report = {
    "missing_fields": [],
    "duplicates": [],
    "inconsistencies": [],
    "summury": {}

}

#check for missing columns
for field in required_fields:
    if field not in df.columns:
        validation_report["missing_fields"].append(f"Missing column: {field}")


#check for missing values
missing_values = df[df.isnull().any(axis=1)]
if not missing_values.empty:
    validation_report["missing_fields"].append(f"Missing column: {field}")

#Detect duplicates only by vehiculeID
#duplicates = df[df.duplicated(subset=["vehicleID"], keep=False)]
#if not duplicates.empty:
    #validation_report["duplicates"].append(f"Duplicate VehicleID in Rows: {duplicates.index.tolist()}")

duplicates = df[df.duplicated()]
if not duplicates.empty:
    validation_report["duplicates"].append(f"Duplicate Rows: {duplicates.index.tolist()}")


#Summury
validation_report["summury"] = {
    "total_records": len(df),
    "records_with_missing_fields": len(missing_values),
    "duplicate_vehicleIDs": len(duplicates)
}

#Output
with open("validation_report.json", "w") as f:
    json.dump(validation_report, f, indent=4)

print("Validation completed. Report saved as validation_report.json")