import pandas as pd 


df = pd.read_csv(r"C:\Users\AM\Documents\Data Engineer Job\Project work\insurance claim project\data\raw_claims.csv")

print(df.head())
print(df.info())

# Check Null Values 
null_values = df.isnull().sum()
print(null_values)

# no null values

# Check Duplicate Values 
dfa= df.duplicated().sum()
dfa

duplicate_data = df[df.duplicated()]
print(duplicate_data )

# No Duplicate data 

df["incident_date"] = pd.to_datetime(df["incident_date"])
df["incident_date"].dtype

df["total_claim_amount"] = pd.to_numeric(df["total_claim_amount"])
df["total_claim_amount"].dtype

df["injury_claim"] = pd.to_numeric(df["injury_claim"])
df["injury_claim"].dtype

df["vehicle_claim"] = pd.to_numeric(df["vehicle_claim"])
df["vehicle_claim"].dtype

df.to_csv("cleaned_claims.csv", index=False)

print("Data cleaned successfully!")

