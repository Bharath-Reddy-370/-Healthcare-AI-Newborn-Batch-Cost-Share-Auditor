import pandas as pd
from sklearn.ensemble import RandomForestClassifier

# 1. THE DATA: Your historical claims with IDs
data = [
    ['Newborn_claim_1', 5000, 171, 1, 1, 0], # Clean
    ['Newborn_claim_2', 4500, 172, 1, 0, 1], # DISCREPANCY
    ['Newborn_claim_3', 3000, 173, 0, 0, 0], # Clean
    ['Newborn_claim_4', 1500, 174, 1, 0, 1]  # DISCREPANCY
]

columns = ['claim_id', 'amt', 'rev', 'mom_met', 'baby_applied', 'error']
df = pd.DataFrame(data, columns=columns)

# 2. TRAIN THE AI (Using the data to learn the pattern)
X = df[['amt', 'rev', 'mom_met', 'baby_applied']]
y = df['error']
model = RandomForestClassifier(n_estimators=100)
model.fit(X, y)

# 3. BATCH AUDIT: Checking EVERY claim in the list
print("\n" + "="*70)
print("🚀 BHARATH'S HEALTHCARE AI: BATCH NEWBORN COST-SHARE REPORT")
print("="*70)
print(f"{'CLAIM ID':<18} | {'REV':<5} | {'MOM MET?':<10} | {'BABY APP?':<10} | {'RESULT'}")
print("-" * 70)

# We loop through every row in our dataframe to see the AI's prediction
for index, row in df.iterrows():
    # Prepare the data for the AI to check
    check_data = pd.DataFrame([[row['amt'], row['rev'], row['mom_met'], row['baby_applied']]], 
                               columns=['amt', 'rev', 'mom_met', 'baby_applied'])
    
    prediction = model.predict(check_data)
    
    # Format the display strings
    mom_txt = "YES" if row['mom_met'] == 1 else "NO"
    baby_txt = "YES" if row['baby_applied'] == 1 else "NO"
    
    if prediction[0] == 1:
        result_txt = "🚩 DISCREPANCY (Error)"
    else:
        result_txt = "✅ SYNCHRONIZED (Clean)"
        
    print(f"{row['claim_id']:<18} | {row['rev']:<5} | {mom_txt:<10} | {baby_txt:<10} | {result_txt}")

print("="*70)
print("Batch Audit Complete. Logic specifically targeting Rev Codes 171-174.")