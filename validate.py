import pandas as pd
import numpy as np

def validate_predictive_maintenance_dataset(df_or_path):
    """
    Validates the AI Smart Manufacturing Predictive Maintenance Dataset.
    Accepts either a pandas DataFrame or a file path to the CSV.
    """
    if isinstance(df_or_path, str):
        print(f"Loading dataset from: {df_or_path} ...")
        df = pd.read_csv(df_or_path)
    else:
        df = df_or_path.copy()

    print("\n" + "="*60)
    print(" 1. DATASET INTEGRITY & SHAPE CHECKS")
    print("="*60)
    
    total_rows, total_cols = df.shape
    print(f"• Total Records: {total_rows:,}")
    print(f"• Total Features/Columns: {total_cols}")
    
    # Missing values check
    missing_count = df.isnull().sum().sum()
    print(f"• Missing Values: {missing_count} {'[PASS]' if missing_count == 0 else '[FAIL]'}")
    
    # Full duplicate rows check
    duplicate_rows = df.duplicated().sum()
    print(f"• Exact Duplicate Records: {duplicate_rows} {'[PASS]' if duplicate_rows == 0 else '[FAIL]'}")
    
    # Duplicate monitoring IDs check
    dup_mon_ids = df['monitoring_id'].duplicated().sum()
    print(f"• Duplicate Monitoring IDs: {dup_mon_ids} {'[PASS]' if dup_mon_ids == 0 else '[FAIL]'}")

    print("\n" + "="*60)
    print(" 2. MACHINE IDENTIFICATION & TIME-SERIES BALANCING")
    print("="*60)
    
    unique_machines = df['machine_id'].nunique()
    records_per_mch = df.groupby('machine_id').size()
    min_recs, max_recs, mean_recs = records_per_mch.min(), records_per_mch.max(), records_per_mch.mean()
    
    print(f"• Unique Machine Count: {unique_machines:,}")
    print(f"• Records per Machine: Min={min_recs}, Max={max_recs}, Mean={mean_recs:.1f}")
    
    # Ensure timestamps are strictly increasing per machine
    df['timestamp_dt'] = pd.to_datetime(df['timestamp'])
    df_sorted = df.sort_values(['machine_id', 'timestamp_dt'])
    time_diffs = df_sorted.groupby('machine_id')['timestamp_dt'].diff()
    non_positive_time = (time_diffs <= pd.Timedelta(0)).sum()
    print(f"• Time-series Chronological Order Violations: {non_positive_time} {'[PASS]' if non_positive_time == 0 else '[FAIL]'}")

    print("\n" + "="*60)
    print(" 3. DOMAIN VALUE RANGE CHECKS")
    print("="*60)
    
    range_rules = {
        'load_percentage': (0, 100),
        'humidity_percent': (0, 100),
        'bearing_health': (0, 100),
        'motor_health': (0, 100),
        'pump_health': (0, 100),
        'hydraulic_health': (0, 100),
        'electrical_health': (0, 100),
        'cooling_system_health': (0, 100),
        'machine_health_score': (0, 100),
        'failure_probability': (0, 100),
        'temperature_anomaly_score': (0, 100),
        'vibration_anomaly_score': (0, 100),
        'pressure_anomaly_score': (0, 100),
        'electrical_anomaly_score': (0, 100),
        'energy_anomaly_score': (0, 100),
        'remaining_useful_life_hours': (0, np.inf)
    }

    range_violations = 0
    for col, (min_val, max_val) in range_rules.items():
        if col in df.columns:
            invalid_mask = (df[col] < min_val) | (df[col] > max_val)
            invalid_cnt = invalid_mask.sum()
            if invalid_cnt > 0:
                print(f"  [FAIL] {col}: {invalid_cnt} values out of range [{min_val}, {max_val}]")
                range_violations += invalid_cnt
            else:
                print(f"  [PASS] {col}: All values in [{min_val}, {max_val}]")
                
    if range_violations == 0:
        print("• All range validations passed successfully!")

    print("\n" + "="*60)
    print(" 4. TARGET LOGIC & CONSISTENCY CHECKS")
    print("="*60)
    
    # Rule 1: machine_failure == 0 must have failure_type == 'No Failure'
    rule1_violations = len(df[(df['machine_failure'] == 0) & (df['failure_type'] != 'No Failure')])
    print(f"• Rule 1 (Healthy machines labeled with failure type): {rule1_violations} {'[PASS]' if rule1_violations == 0 else '[FAIL]'}")
    
    # Rule 2: machine_failure == 1 must NOT have failure_type == 'No Failure'
    rule2_violations = len(df[(df['machine_failure'] == 1) & (df['failure_type'] == 'No Failure')])
    print(f"• Rule 2 (Failed machines labeled as 'No Failure'): {rule2_violations} {'[PASS]' if rule2_violations == 0 else '[FAIL]'}")

    # Rule 3: Check failure rate split (should be ~90% / 10%)
    fail_rate = df['machine_failure'].mean() * 100
    print(f"• Machine Failure Target Distribution: {100 - fail_rate:.2f}% Healthy (0) / {fail_rate:.2f}% Failed (1)")
    
    # Rule 4: Priority alignment with failure_probability
    priority_mismatches = len(df[
        ((df['failure_probability'] >= 75) & (df['maintenance_priority'] != 'Critical')) |
        ((df['failure_probability'] < 25) & (df['maintenance_priority'] != 'Low'))
    ])
    print(f"• Maintenance Priority Risk Logic Mismatches: {priority_mismatches} {'[PASS]' if priority_mismatches == 0 else '[FAIL]'}")

    print("\n" + "="*60)
    print(" 5. PHYSICAL CORRELATION & SANITY CHECKS")
    print("="*60)
    
    # Check physical relationships (e.g., negative correlation between health and failure prob/vibration)
    corr_health_failprob = df['machine_health_score'].corr(df['failure_probability'])
    corr_health_rul = df['machine_health_score'].corr(df['remaining_useful_life_hours'])
    corr_bearing_vib = df['bearing_health'].corr(df['vibration_mm_s'])
    
    print(f"• Correlation (Health Score ↔ Failure Probability): {corr_health_failprob:.3f} (Expected < -0.5)")
    print(f"• Correlation (Health Score ↔ Remaining Useful Life): {corr_health_rul:.3f} (Expected > +0.5)")
    print(f"• Correlation (Bearing Health ↔ Vibration): {corr_bearing_vib:.3f} (Expected < -0.3)")
    
    correlations_pass = (corr_health_failprob < -0.5) and (corr_health_rul > 0.5) and (corr_bearing_vib < -0.3)
    print(f"• Physical Logic & Correlation Test: {'[PASS]' if correlations_pass else '[WARNING - Weak physical correlations]'}")

    print("\n" + "="*60)
    print(" VALIDATION SUMMARY")
    print("="*60)
    total_failures = missing_count + duplicate_rows + dup_mon_ids + non_positive_time + range_violations + rule1_violations + rule2_violations + priority_mismatches
    if total_failures == 0 and correlations_pass:
        print("RESULT: SUCCESS - Dataset fully valid and ready for ML modeling!")
    else:
        print(f"RESULT: COMPLETED WITH {total_failures} ISSUES/WARNINGS - Review logs above.")

if __name__ == "__main__":
    # Validate generated dataset file
    dataset_file = "ai_smart_manufacturing_predictive_maintenance.csv"
    validate_predictive_maintenance_dataset(dataset_file)
